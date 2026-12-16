"""Run the code-proof skill's breeze checker and replayer on Windows, unedited.

breeze_check.py and breeze_replay.py are written for Linux and macOS. On
Windows two of the calls they make do not exist:

- breeze_check.py starts every Lean run in a session of its own and ends it
  with os.killpg(pid, SIGKILL), so that nothing the checked file started
  outlives the run. Windows has no os.killpg.
- breeze_replay.py imports `resource` and passes `preexec_fn` to
  subprocess.run, to set the core-file limit to 0 before valgrind runs.
  Windows has neither.

This wrapper loads each script from the skill folder as a module, without
editing it, and replaces only its `run` function. The replacement starts the
command suspended, puts it in a Windows Job Object made with
JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE, and only then lets it run, so every
process the command starts belongs to the job. Closing the job, after a
time-out or a normal exit, kills them all: the same guarantee killpg gave.
The core-file limit is dropped, since Windows writes no core files. Return
values and time-outs are the scripts' own. After the checker's verdict the
wrapper adds one line of its own, `breeze-win: the audit printed ...`, with the
axioms the audit found (the checker reads that line but does not print it).

    python -X utf8 tools/breeze_win.py check  <Verify.lean> [--freeze]
    python -X utf8 tools/breeze_win.py replay <run dir>

`-X utf8` is required: the checker reads and writes the Lean file in the
default encoding, which on this PC is cp949 otherwise.
"""

from __future__ import annotations

import ctypes
import functools
import importlib.util
import subprocess
import sys
import types
from ctypes import wintypes
from pathlib import Path

SKILL_BIN = (
    Path(__file__).resolve().parent.parent / ".claude" / "skills" / "code-proof" / "breeze" / "bin"
)

_k32 = ctypes.WinDLL("kernel32", use_last_error=True)

CREATE_SUSPENDED = 0x00000004
JOB_OBJECT_EXTENDED_LIMIT_INFORMATION = 9
JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE = 0x00002000
TH32CS_SNAPTHREAD = 0x00000004
THREAD_SUSPEND_RESUME = 0x0002
INVALID_HANDLE_VALUE = wintypes.HANDLE(-1).value


class _IoCounters(ctypes.Structure):
    _fields_ = [
        (name, ctypes.c_ulonglong)
        for name in (
            "ReadOperationCount",
            "WriteOperationCount",
            "OtherOperationCount",
            "ReadTransferCount",
            "WriteTransferCount",
            "OtherTransferCount",
        )
    ]


class _BasicLimit(ctypes.Structure):
    _fields_ = [
        ("PerProcessUserTimeLimit", ctypes.c_int64),
        ("PerJobUserTimeLimit", ctypes.c_int64),
        ("LimitFlags", wintypes.DWORD),
        ("MinimumWorkingSetSize", ctypes.c_size_t),
        ("MaximumWorkingSetSize", ctypes.c_size_t),
        ("ActiveProcessLimit", wintypes.DWORD),
        ("Affinity", ctypes.c_size_t),
        ("PriorityClass", wintypes.DWORD),
        ("SchedulingClass", wintypes.DWORD),
    ]


class _ExtendedLimit(ctypes.Structure):
    _fields_ = [
        ("BasicLimitInformation", _BasicLimit),
        ("IoInfo", _IoCounters),
        ("ProcessMemoryLimit", ctypes.c_size_t),
        ("JobMemoryLimit", ctypes.c_size_t),
        ("PeakProcessMemoryUsed", ctypes.c_size_t),
        ("PeakJobMemoryUsed", ctypes.c_size_t),
    ]


class _ThreadEntry(ctypes.Structure):
    _fields_ = [
        ("dwSize", wintypes.DWORD),
        ("cntUsage", wintypes.DWORD),
        ("th32ThreadID", wintypes.DWORD),
        ("th32OwnerProcessID", wintypes.DWORD),
        ("tpBasePri", wintypes.LONG),
        ("tpDeltaPri", wintypes.LONG),
        ("dwFlags", wintypes.DWORD),
    ]


def _sig(fn, restype, *argtypes):
    fn.restype = restype
    fn.argtypes = argtypes


_sig(_k32.CreateJobObjectW, wintypes.HANDLE, wintypes.LPVOID, wintypes.LPCWSTR)
_sig(
    _k32.SetInformationJobObject,
    wintypes.BOOL,
    wintypes.HANDLE,
    ctypes.c_int,
    wintypes.LPVOID,
    wintypes.DWORD,
)
_sig(_k32.AssignProcessToJobObject, wintypes.BOOL, wintypes.HANDLE, wintypes.HANDLE)
_sig(_k32.CloseHandle, wintypes.BOOL, wintypes.HANDLE)
_sig(_k32.CreateToolhelp32Snapshot, wintypes.HANDLE, wintypes.DWORD, wintypes.DWORD)
_sig(_k32.Thread32First, wintypes.BOOL, wintypes.HANDLE, ctypes.POINTER(_ThreadEntry))
_sig(_k32.Thread32Next, wintypes.BOOL, wintypes.HANDLE, ctypes.POINTER(_ThreadEntry))
_sig(_k32.OpenThread, wintypes.HANDLE, wintypes.DWORD, wintypes.BOOL, wintypes.DWORD)
_sig(_k32.ResumeThread, wintypes.DWORD, wintypes.HANDLE)


def _fail() -> OSError:
    return ctypes.WinError(ctypes.get_last_error())


def _new_job() -> int:
    job = _k32.CreateJobObjectW(None, None)
    if not job:
        raise _fail()
    info = _ExtendedLimit()
    info.BasicLimitInformation.LimitFlags = JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
    if not _k32.SetInformationJobObject(
        job, JOB_OBJECT_EXTENDED_LIMIT_INFORMATION, ctypes.byref(info), ctypes.sizeof(info)
    ):
        err = _fail()
        _k32.CloseHandle(job)
        raise err
    return job


def _resume(pid: int) -> int:
    """Resume every thread of a process started with CREATE_SUSPENDED; how many."""
    snap = _k32.CreateToolhelp32Snapshot(TH32CS_SNAPTHREAD, 0)
    if snap == INVALID_HANDLE_VALUE:
        raise _fail()
    resumed = 0
    try:
        entry = _ThreadEntry()
        entry.dwSize = ctypes.sizeof(entry)
        more = _k32.Thread32First(snap, ctypes.byref(entry))
        while more:
            if entry.th32OwnerProcessID == pid:
                th = _k32.OpenThread(THREAD_SUSPEND_RESUME, False, entry.th32ThreadID)
                if not th:
                    raise _fail()
                try:
                    if _k32.ResumeThread(th) == 0xFFFFFFFF:
                        raise _fail()
                    resumed += 1
                finally:
                    _k32.CloseHandle(th)
            more = _k32.Thread32Next(snap, ctypes.byref(entry))
    finally:
        _k32.CloseHandle(snap)
    return resumed


def _start(argv: list[str], **kw) -> tuple[subprocess.Popen, int]:
    """Popen `argv` inside a kill-on-close job; the caller closes the job."""
    job = _new_job()
    try:
        proc = subprocess.Popen(argv, creationflags=CREATE_SUSPENDED, **kw)
    except BaseException:
        _k32.CloseHandle(job)
        raise
    try:
        if not _k32.AssignProcessToJobObject(job, int(proc._handle)):
            raise _fail()
        if _resume(proc.pid) == 0:
            raise OSError(f"no thread of process {proc.pid} to resume")
    except BaseException:
        proc.kill()
        proc.communicate()
        _k32.CloseHandle(job)
        raise
    return proc, job


#: The audit's own result line (`breeze-audit: OK <axioms>`), which the checker
#: reads but does not print; shown after the verdict so the report can cite the axioms.
audit_line: str | None = None


def check_run(argv: list[str], cwd: Path, timeout: int) -> tuple[int, str]:
    """breeze_check.run, with the job in place of the session and killpg."""
    rc, out = _check_run(argv, cwd, timeout)
    if "--run" in argv:
        global audit_line
        lines = [ln for ln in out.splitlines() if ln.startswith("breeze-audit:")]
        audit_line = lines[0] if len(lines) == 1 else None
    return rc, out


def _check_run(argv: list[str], cwd: Path, timeout: int) -> tuple[int, str]:
    proc, job = _start(
        argv,
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        errors="replace",
    )
    try:
        try:
            out, _ = proc.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            _k32.CloseHandle(job)
            job = None
            proc.communicate()
            return -1, f"timed out after {timeout} s"
    finally:
        if job is not None:
            # Whatever the run left running dies with the job, as with killpg.
            _k32.CloseHandle(job)
    return proc.returncode, out


def replay_run(
    timeout_s: int, cmd: list[str], cwd: Path, env: dict[str, str] | None = None
) -> tuple[int, str]:
    """breeze_replay.run without preexec_fn; a timeout is status -1000, as there."""
    proc, job = _start(
        cmd, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
    )
    try:
        try:
            out, err = proc.communicate(timeout=timeout_s)
        except subprocess.TimeoutExpired:
            _k32.CloseHandle(job)
            job = None
            proc.communicate()
            return -1000, f"timed out after {timeout_s} s"
    finally:
        if job is not None:
            _k32.CloseHandle(job)
    return proc.returncode, out + err


def _load(name: str) -> types.ModuleType:
    path = SKILL_BIN / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise SystemExit(f"breeze-win: cannot load {path}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def main() -> int:
    if not sys.flags.utf8_mode:
        print("breeze-win: run with python -X utf8", file=sys.stderr)
        return 2
    if len(sys.argv) < 2 or sys.argv[1] not in ("check", "replay"):
        print(__doc__.strip().splitlines()[0], file=sys.stderr)
        print("usage: breeze_win.py check <Verify.lean> [--freeze] | replay <run dir>", file=sys.stderr)
        return 2
    which, rest = sys.argv[1], sys.argv[2:]
    if which == "check":
        mod = _load("breeze_check")
        mod.run = check_run
    else:
        # Only so that `import resource` succeeds; the run that would call it is replaced.
        stub = types.ModuleType("resource")
        stub.RLIMIT_CORE = 4
        stub.setrlimit = lambda *_: None
        sys.modules.setdefault("resource", stub)
        mod = _load("breeze_replay")
        mod.run = functools.partial(replay_run, mod.TIMEOUT_S)
    sys.argv = [str(SKILL_BIN / f"breeze_{which}.py"), *rest]
    status = mod.main()
    if which == "check" and audit_line is not None:
        print(f"breeze-win: the audit printed `{audit_line}`")
    return status


if __name__ == "__main__":
    sys.exit(main())
