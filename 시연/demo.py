"""code-proof 스킬 예시(transfer) 시연 스크립트.

시연/시연_시작.cmd 를 두 번 눌러 연다. 화면마다 Enter 를 누르면 다음 단계로 넘어간다.
Lean 검사 넷(버그가 있는 함수, 수정한 함수, 명세 점검, 받지 않는 증명)은 시작할 때
뒤에서 차례로 돌기 시작하고, 각 단계에서 끝날 때까지 기다린 뒤 출력을 보여 준다.
실시간 실행이 실패하면 미리 실행해 둔 결과(저장된_결과/)를 보여 주고 그렇다고 밝힌다.

    python -I -X utf8 시연/demo.py            # 시연
    python -I -X utf8 시연/demo.py --auto     # 멈추지 않고 끝까지(리허설)

실행할 때마다 화면 내용과 명령 출력을 시연/실행기록/<시각>/ 에 남긴다.
예시 파일은 수정하지 않는다. 받지 않는 증명을 보이는 파일은 임시 폴더에 만들고 끝나면 지운다.
"""

from __future__ import annotations

import ctypes
import datetime as dt
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
EX = ROOT / "examples" / "transfer"
RUNS = EX / ".code-proof" / "breeze"
LEAN_PKG = ROOT / ".claude" / "skills" / "code-proof" / "breeze" / "lean"
WIN = os.name == "nt"
TOOL = "tools/breeze_win.py"  # 윈도우: 스킬의 검사·재현 스크립트를 이 도구로 실행한다
SKILL_BIN = ROOT / ".claude" / "skills" / "code-proof" / "breeze" / "bin"  # 맥·리눅스: 그대로 실행한다
PYCMD = "python" if WIN else "python3"  # 화면에 보이는 명령의 이름
CHECK = f"{PYCMD} tools/breeze_win.py check" if WIN else f"{PYCMD} .claude/skills/code-proof/breeze/bin/breeze_check.py"
REPLAY = f"{PYCMD} tools/breeze_win.py replay" if WIN else f"{PYCMD} .claude/skills/code-proof/breeze/bin/breeze_replay.py"
SAVED = HERE / "저장된_결과"
AUTO = "--auto" in sys.argv
PY = sys.executable

ELAN = Path.home() / ".elan" / "bin"
os.environ["PATH"] = str(ELAN) + os.pathsep + os.environ.get("PATH", "")


def check_argv(path: Path, freeze: bool = False) -> list[str]:
    extra = ["--freeze"] if freeze else []
    if WIN:
        return [PY, "-I", "-X", "utf8", TOOL, "check", *extra, str(path)]
    return [PY, "-I", "-X", "utf8", str(SKILL_BIN / "breeze_check.py"), *extra, str(path)]


def replay_argv(run_dir: Path) -> list[str]:
    if WIN:
        return [PY, "-I", "-X", "utf8", TOOL, "replay", str(run_dir)]
    return [PY, "-I", "-X", "utf8", str(SKILL_BIN / "breeze_replay.py"), str(run_dir)]

STAMP = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
LOG = HERE / "실행기록" / STAMP
LOG.mkdir(parents=True, exist_ok=True)
TMP = Path(tempfile.mkdtemp(prefix="code-proof-demo-"))

SCREEN: list[str] = []
COLOR = sys.stdout.isatty()
ESC = {
    "t": "\x1b[1;36m",  # 단계 제목
    "d": "\x1b[90m",  # 흐린 글자(경로, 명령)
    "g": "\x1b[1;32m",  # 통과
    "r": "\x1b[1;31m",  # 실패, 반례
    "y": "\x1b[33m",  # 강조한 코드 줄
    "b": "\x1b[1m",
    "x": "\x1b[0m",
}
ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")


def c(key: str, s: str) -> str:
    return f"{ESC[key]}{s}{ESC['x']}" if COLOR else s


def enable_vt() -> None:
    if os.name != "nt":
        return
    k = ctypes.windll.kernel32
    h = k.GetStdHandle(-11)
    mode = ctypes.c_uint32()
    if k.GetConsoleMode(h, ctypes.byref(mode)):
        k.SetConsoleMode(h, mode.value | 0x0004)


def say(s: str = "") -> None:
    print(s, flush=True)
    SCREEN.append(ANSI.sub("", s))


def width() -> int:
    return max(60, min(shutil.get_terminal_size((100, 30)).columns - 1, 100))


def rule() -> None:
    say(c("d", "─" * width()))


def pause() -> None:
    if AUTO:
        say()
        return
    try:
        input(c("d", "\n  Enter ▶ 다음 "))
    except EOFError:
        pass


def header(no: int, total: int, title: str) -> None:
    if COLOR and not AUTO:
        print("\x1b[2J\x1b[H", end="")
    say()
    rule()
    say(c("t", f"  {no} / {total}   {title}" if no else f"  {title}"))
    rule()
    say()


def note(*lines: str) -> None:
    for ln in lines:
        say(f"  {ln}")


def pad(s: str, cols: int) -> str:
    """한글을 두 칸으로 세어 cols 칸에 맞춘다."""
    import unicodedata

    w = sum(2 if unicodedata.east_asian_width(ch) in "WF" else 1 for ch in s)
    return s + " " * max(1, cols - w)


# ── 파일 발췌 ──────────────────────────────────────────────────────────────


def lines_of(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()


def find(path: Path, needle: str, start: int = 1) -> int:
    for i, ln in enumerate(lines_of(path)[start - 1 :], start):
        if needle in ln:
            return i
    raise SystemExit(f"찾지 못함: {needle!r} in {path}")


def show(path: Path, first: int, last: int, mark: set[int] | None = None) -> None:
    rel = path.relative_to(ROOT).as_posix()
    say(c("d", f"  {rel}  {first}–{last}행"))
    src = lines_of(path)
    for i in range(first, last + 1):
        text = src[i - 1]
        body = c("y", text) if mark and i in mark else text
        say(f"  {c('d', f'{i:>3}')}  {body}")
    say()


# ── 명령 실행 ──────────────────────────────────────────────────────────────


def run(cmd: list[str], cwd: Path, env: dict | None = None, timeout: int = 900):
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, timeout=timeout)
        text = (p.stdout + p.stderr).decode("utf-8", "replace").replace("\r\n", "\n")
        return p.returncode, text, time.time() - t0
    except Exception as e:  # 종류만 남긴다
        return None, f"(실행 실패: {type(e).__name__})", time.time() - t0


def shown_cmd(display: str) -> None:
    say(c("d", f"  > {display}"))


def print_output(text: str, limit: int = 14) -> None:
    rows = [r for r in text.rstrip().splitlines()]
    for r in rows[:limit]:
        if "PASS" in r or "passed" in r or "REPRODUCED" in r:
            say("    " + c("g", r))
        elif "FAIL" in r or "error" in r:
            say("    " + c("r", r))
        else:
            say("    " + r)
    if len(rows) > limit:
        say(c("d", f"    … ({len(rows) - limit}줄 더, 전체는 실행기록 폴더에)"))
    say()


def saved(name: str) -> str | None:
    f = SAVED / f"{name}.txt"
    return f.read_text(encoding="utf-8") if f.is_file() else None


def live_or_saved(name: str, rc, text: str, ok: bool) -> bool:
    """실시간 결과를 보여 주고, 예상과 다르면 미리 실행한 결과도 함께 보여 준다."""
    (LOG / f"{name}.txt").write_text(text, encoding="utf-8")
    print_output(text)
    if ok:
        return True
    say(c("r", f"  실시간 실행이 예상과 다르게 끝났다(종료 코드 {rc})."))
    old = saved(name)
    if old is not None:
        stamp = (SAVED / "기록.txt").read_text(encoding="utf-8").splitlines()[0] if (SAVED / "기록.txt").is_file() else ""
        say(c("d", f"  미리 실행해 둔 결과({stamp}):"))
        print_output(old)
    return False


def quick(name: str, display: str, cmd: list[str], cwd: Path, expect: str, env=None) -> bool:
    shown_cmd(display)
    rc, text, _ = run(cmd, cwd, env)
    return live_or_saved(name, rc, text, expect in text)


# ── 뒤에서 차례로 도는 Lean 검사 ──────────────────────────────────────────


class Job:
    def __init__(self, name: str, display: str, cmd: list[str], cwd: Path, ok):
        self.name, self.display, self.cmd, self.cwd, self.ok = name, display, cmd, cwd, ok
        self.done = threading.Event()
        self.rc = None
        self.text = ""
        self.secs = 0.0
        self.started: float | None = None


def worker(jobs: list[Job]) -> None:
    for j in jobs:
        j.started = time.time()
        j.rc, j.text, j.secs = run(j.cmd, j.cwd)
        j.done.set()


def wait_show(j: Job) -> bool:
    shown_cmd(j.display)
    t0 = time.time()
    while not j.done.wait(0.5):
        if j.started is None:
            msg = "앞의 검사가 끝나기를 기다리는 중"
        else:
            msg = f"Lean 검사 중 … {int(time.time() - j.started)}초"
        if COLOR:
            print(f"\r    {c('d', msg)}   ", end="", flush=True)
    if COLOR and time.time() - t0 > 0.6:
        print("\r" + " " * 50 + "\r", end="", flush=True)
    ok = j.ok(j.rc, j.text)
    good = live_or_saved(j.name, j.rc, j.text, ok)
    say(c("d", f"  검사에 걸린 시간 {j.secs:.0f}초"))
    say()
    return good


def make_tampered() -> dict[str, Path]:
    """받지 않는 증명 넷을 임시 폴더에 만든다. 예시 파일은 그대로 둔다."""
    src_dir = RUNS / "transfer"
    verify = (src_dir / "Verify.lean").read_text(encoding="utf-8")
    ledger = (src_dir / "LEDGER.md").read_text(encoding="utf-8")
    proof_at = verify.index("/-! ## Proof")
    head = verify[:proof_at]
    out: dict[str, Path] = {}

    def put(name: str, text: str) -> None:
        d = TMP / name
        d.mkdir()
        (d / "Verify.lean").write_text(text, encoding="utf-8")
        (d / "LEDGER.md").write_text(ledger, encoding="utf-8")
        out[name] = d / "Verify.lean"

    put("sorry", head + "/-! ## Proof -/\n\ntheorem transfer_ok : Holds spec prog := by\n  sorry\n\nend BreezeRuns.Transfer\n")
    put(
        "axiom",
        head
        + "/-! ## Proof -/\n\naxiom trust_me : Holds spec prog\n\n"
        + "theorem transfer_ok : Holds spec prog := trust_me\n\nend BreezeRuns.Transfer\n",
    )
    weakened = verify.replace('    (e.state.arr "bal").sum = (σ.arr "bal").sum ∧\n', "", 1)
    assert weakened != verify
    put("spec", weakened)

    # 수정한 함수의 Verify.lean 에서 인코딩만 버그가 있는 함수의 것으로 바꾸고 새로 고정한다.
    # 증명은 그대로 두므로, 검사가 실패하는 이유는 증명이 이 인코딩에 맞지 않는 것뿐이다.
    fixed = (RUNS / "transfer_fixed" / "Verify.lean").read_text(encoding="utf-8")

    def block(t: str) -> str:
        a = t.index("def transfer : Proc where")
        return t[a : t.index("def main : Proc where", a)]

    borrowed = fixed.replace(block(fixed), block(verify), 1)
    self_move = "example : result [5, 0] 0 0 3 = some [5, 0] := by decide\n"
    assert self_move in borrowed
    borrowed = borrowed.replace(self_move, "", 1)  # 수정한 함수에만 맞는 테스트 확인 한 줄
    d = TMP / "borrowed"
    d.mkdir()
    (d / "Verify.lean").write_text(borrowed, encoding="utf-8")
    rc, text, _ = run(check_argv(d / "Verify.lean", freeze=True), ROOT)
    digest = text.strip().splitlines()[-1] if text.strip() else ""
    (d / "LEDGER.md").write_text(f"# borrowed\n\nfrozen: {digest}\n", encoding="utf-8")
    out["borrowed"] = d / "Verify.lean"
    return out


# ── 시연 ──────────────────────────────────────────────────────────────────


def preflight() -> list[str]:
    missing = []
    if not (SKILL_BIN / "breeze_check.py").is_file():
        missing.append("스킬 설치(.claude/skills/code-proof)")
    if shutil.which("lake") is None:
        missing.append("Lean(elan 의 lake)")
    if not (EX / "transfer.py").is_file():
        missing.append("예시 파일(examples/transfer)")
    return missing


def main() -> int:
    enable_vt()
    if COLOR and not WIN and not AUTO:
        print("\x1b[8;46;124t", end="", flush=True)  # 맥 터미널 창을 시연에 맞는 크기로
    missing = preflight()
    if missing:
        say(c("r", "  시연 준비가 덜 되었다: " + ", ".join(missing)))
        say("  맥에서는 시연/맥_설치.sh, 윈도우에서는 README 의 「다시 실행하기」를 먼저 실행한다.")
        return 2
    total = 7
    tampered = make_tampered()

    def check_cmd(path: Path) -> list[str]:
        return check_argv(path)

    def rel(p: Path) -> str:
        return p.relative_to(ROOT).as_posix()

    spec_gap = EX / "spec_check" / "SpecGap.lean"
    jobs = [
        Job(
            "검사_버그가있는함수",
            f"{CHECK} {rel(RUNS / 'transfer' / 'Verify.lean')}",
            check_cmd(RUNS / "transfer" / "Verify.lean"),
            ROOT,
            lambda rc, t: rc == 0 and "PASS transfer_not_ok (wp refutation)" in t,
        ),
        Job(
            "검사_수정한함수",
            f"{CHECK} {rel(RUNS / 'transfer_fixed' / 'Verify.lean')}",
            check_cmd(RUNS / "transfer_fixed" / "Verify.lean"),
            ROOT,
            lambda rc, t: rc == 0 and "PASS transfer_ok (wp proof)" in t,
        ),
        Job(
            "명세점검_SpecGap",
            f"lake env lean {rel(spec_gap)}   ({rel(LEAN_PKG)} 에서)",
            ["lake", "env", "lean", str(spec_gap)],
            LEAN_PKG,
            lambda rc, t: rc == 0 and t.count("depends on axioms") == 3,
        ),
        Job(
            "받지않음_빌린증명",
            f"{CHECK} <임시 폴더>/borrowed/Verify.lean",
            check_cmd(tampered["borrowed"]),
            ROOT,
            lambda rc, t: rc == 1 and "FAIL compile" in t,
        ),
    ]
    threading.Thread(target=worker, args=(jobs,), daemon=True).start()

    # 0. 첫 화면
    if COLOR and not AUTO:
        print("\x1b[2J\x1b[H", end="")
    say()
    rule()
    say(c("t", "  code-proof 스킬 시연 · transfer 예시"))
    rule()
    say()
    note(
        "Breeze 갈래: 에이전트가 파이썬 함수를 LHL 언어로 옮기고 명세를 증명하거나 반박한다.",
        "판정은 스킬의 검사 스크립트(breeze_check.py)를 거쳐 Lean 커널이 검사한다.",
        "",
        " 1  코드와 테스트",
        " 2  명세와 인코딩",
        " 3  Lean 검사: 버그가 있는 함수",
        " 4  원본 파이썬에서 반례 재현",
        " 5  수정한 함수",
        " 6  명세 점검",
        " 7  검사 스크립트가 받지 않는 증명",
        "",
        c("d", "예시 함수와 테스트 3개는 이 시연을 위해 작성했고, 버그는 알고 넣었다."),
        c("d", "Lean 검사 넷은 지금 뒤에서 차례로 시작한다(하나에 약 1분)."),
    )
    pause()

    results: dict[str, bool] = {}

    # 1. 코드와 테스트
    header(1, total, "코드와 테스트")
    tf = EX / "transfer.py"
    show(tf, find(tf, "def transfer"), find(tf, "bal[dst] = new_dst"))
    results["tests_buggy"] = quick(
        "테스트_버그가있는함수",
        f"{PYCMD} run_tests.py transfer",
        [PY, "-I", "-X", "utf8", "run_tests.py", "transfer"],
        EX,
        "3 of 3 passed",
    )
    note("테스트 3개는 모두 통과한다.")
    pause()

    # 2. 명세와 인코딩
    header(2, total, "명세와 인코딩")
    v = RUNS / "transfer" / "Verify.lean"
    note("docstring 의 두 문장(전조건, 후조건)을 Lean 명세로 옮긴 것:")
    say()
    show(v, find(v, "def spec : Spec"), find(v, "(∀ k, k < (e.state.arr"), {find(v, '(e.state.arr "bal").sum')})
    note("함수를 LHL 언어로 옮긴 인코딩(파이썬처럼 두 원소를 먼저 읽고 나중에 쓴다):")
    say()
    show(v, find(v, "def transfer : Proc"), find(v, '"bal" ⟦V "dst"⟧'))
    note(
        "인코딩과 명세는 증명을 쓰기 전에 해시로 고정했다(LEDGER.md 의 frozen 줄).",
        "검사 스크립트는 이 해시가 다르면 컴파일하기 전에 실패로 판정한다.",
    )
    pause()

    # 3. Lean 검사: 버그가 있는 함수
    header(3, total, "Lean 검사: 버그가 있는 함수")
    t_line = find(v, "theorem transfer_not_ok")
    show(v, t_line, t_line + 4, {t_line, t_line + 2, t_line + 3})
    results["check_buggy"] = wait_show(jobs[0])
    note(
        "판정은 반박(refutation): 명세가 성립하지 않는다는 정리를 커널이 받아들였다.",
        "반례는 bal = [5, 0], src = dst = 0, amount = 3. 실행이 끝나면 bal = [8, 0] 이다.",
        "같은 계좌로 옮기면 원소의 합이 5에서 8로 늘어 후조건(원소의 합은 그대로)을 어긴다.",
    )
    pause()

    # 4. 원본 파이썬에서 반례 재현
    header(4, total, "원본 파이썬에서 반례 재현")
    note("Lean 의 판정은 인코딩에 대한 것이므로, 수정하지 않은 원본으로 반례를 다시 실행한다.")
    say()
    results["replay"] = quick(
        "재현",
        f"{REPLAY} {rel(RUNS / 'transfer')}",
        replay_argv(RUNS / "transfer"),
        ROOT,
        "breeze-replay: REPRODUCED",
    )
    note("원본 transfer.py 에서도 원소의 합이 5에서 8로 늘어난다.")
    pause()

    # 5. 수정한 함수
    header(5, total, "수정한 함수")
    ff = EX / "transfer_fixed.py"
    note("버그가 있는 함수(두 원소를 먼저 읽고 나중에 쓴다):")
    say()
    show(tf, find(tf, "new_src = bal[src]"), find(tf, "bal[dst] = new_dst"))
    note("수정한 함수(원소를 하나씩 읽어 바로 쓴다):")
    say()
    show(ff, find(ff, "bal[src] = bal[src]"), find(ff, "bal[dst] = bal[dst]"), {find(ff, "bal[src] = bal[src]"), find(ff, "bal[dst] = bal[dst]")})
    results["tests_fixed"] = quick(
        "테스트_수정한함수",
        f"{PYCMD} run_tests.py transfer_fixed",
        [PY, "-I", "-X", "utf8", "run_tests.py", "transfer_fixed"],
        EX,
        "3 of 3 passed",
    )
    results["check_fixed"] = wait_show(jobs[1])
    note(
        "판정은 증명(proof): 전조건을 만족하는 모든 입력에서 실행이 결함 없이 끝나고",
        "후조건(원소의 합은 그대로, 음수인 원소 없음)을 만족한다는 정리 Holds spec prog 이다.",
    )
    pause()

    # 6. 명세 점검
    header(6, total, "명세 점검")
    nf = EX / "spec_check" / "transfer_noop.py"
    note("아무 일도 하지 않는 transfer 를 만들어 명세 ①이 이것을 걸러 내는지 본다.")
    say()
    show(nf, find(nf, "def transfer"), find(nf, "return None"))
    env = dict(os.environ, PYTHONPATH=str(EX / "spec_check"))
    results["tests_noop"] = quick(
        "테스트_아무일도안하는함수",
        f"PYTHONPATH=spec_check {PYCMD} run_tests.py transfer_noop",
        [PY, "-X", "utf8", "run_tests.py", "transfer_noop"],
        EX,
        "1 of 3 passed",
        env=env,
    )
    results["specgap"] = wait_show(jobs[2])
    note(
        "noop_meets_spec1   아무 일도 하지 않는 함수가 명세 ①(docstring 문장 2·3)을 만족한다.",
        "noop_fails_spec2   첫 문장(옮긴다)까지 담은 명세 ②는 만족하지 않는다.",
        "buggy_fails_spec2  버그가 있는 함수는 명세 ②도 만족하지 않는다.",
        "",
        "커널은 증명이 명세를 따르는지 검사한다. 명세가 의도를 다 담았는지는 사람이 본다.",
    )
    pause()

    # 7. 검사 스크립트가 받지 않는 증명
    header(7, total, "검사 스크립트가 받지 않는 증명")
    note("임시 폴더에 Verify.lean 을 복사해 네 가지로 고쳐 넣었다. 예시 파일은 그대로다.", "")
    cases = [
        ("sorry", "증명을 비워 두고(sorry) 함수가 맞다고 주장", "FAIL form"),
        ("axiom", "공리를 하나 더해(axiom) 함수가 맞다고 주장", "FAIL form"),
        ("spec", "명세에서 원소의 합이 그대로라는 조건을 지워 약하게 바꿈", "FAIL frozen"),
    ]
    for name, what, expect in cases:
        say(c("b", f"  {what}"))
        rc, text, _ = run(check_argv(tampered[name]), ROOT)
        (LOG / f"받지않음_{name}.txt").write_text(text, encoding="utf-8")
        shown_cmd(f"{CHECK} <임시 폴더>/{name}/Verify.lean")
        first = text.strip().splitlines()[0] if text.strip() else text
        print_output(first)
        results[f"tamper_{name}"] = rc == 1 and expect in first
    say(c("b", "  수정한 함수의 증명을 그대로 두고 인코딩만 버그가 있는 함수로 바꿈(새로 고정)"))
    j = jobs[3]
    shown_cmd(j.display)
    t0 = time.time()
    while not j.done.wait(0.5):
        msg = "앞의 검사가 끝나기를 기다리는 중" if j.started is None else f"Lean 검사 중 … {int(time.time() - j.started)}초"
        if COLOR:
            print(f"\r    {c('d', msg)}   ", end="", flush=True)
    if COLOR and time.time() - t0 > 0.6:
        print("\r" + " " * 50 + "\r", end="", flush=True)
    (LOG / f"{j.name}.txt").write_text(j.text, encoding="utf-8")
    rows = j.text.strip().splitlines()
    first_err = next((r for r in rows[1:] if ": error" in r), "")
    first_err = re.sub(r"^.*[\\/](CheckedRun\.lean)", r"\1", first_err)[:150]
    print_output("\n".join([rows[0] if rows else ""] + ([first_err] if first_err else [])))
    results["tamper_borrowed"] = j.ok(j.rc, j.text)
    if not results["tamper_borrowed"]:
        old = saved(j.name)
        if old:
            say(c("d", "  미리 실행해 둔 결과:"))
            print_output(old.strip().splitlines()[0])
    note(
        "앞의 셋은 Lean 을 실행하기 전에, 마지막은 Lean 이 증명을 받아들이지 않아 실패한다.",
        "통과하려면 고정한 명세 그대로, 표준 공리(propext, Quot.sound, Classical.choice) 외의",
        "공리 없이 커널이 받아들이는 증명이 있어야 한다.",
    )
    pause()

    # 끝 화면
    header(0, total, "정리")
    note(
        pad("버그가 있는 함수", 24) + "테스트 3/3 통과 · Lean 반박(transfer_not_ok) · 원본에서 재현",
        pad("수정한 함수", 24) + "테스트 3/3 통과 · Lean 증명(transfer_ok)",
        pad("아무 일도 안 하는 함수", 24) + "테스트 1/3 통과 · 명세 ① 만족 · 명세 ② 불만족",
        "",
        "증명은 커널이 검사하므로 에이전트가 쓴 증명을 믿지 않아도 된다.",
        "인코딩이 원본과 같은 일을 하는지와 명세가 의도를 다 담았는지는 커널이 보지 않는다.",
        "이 예시에서는 원본과의 대조(입력 108개)와 반례 재현, 명세 점검으로 그 둘을 확인했다.",
    )
    say()
    bad = [k for k, ok in results.items() if not ok]
    say(c("d", f"  실시간 실행 {len(results)}건 가운데 예상과 다른 것 {len(bad)}건" + (f": {', '.join(bad)}" if bad else "")))
    say(c("d", f"  화면과 출력 기록: {LOG.relative_to(ROOT).as_posix()}"))
    (LOG / "화면.txt").write_text("\n".join(SCREEN) + "\n", encoding="utf-8")
    (LOG / "결과.txt").write_text(
        "\n".join(f"{k}\t{'예상대로' if ok else '다름'}" for k, ok in results.items())
        + "\n"
        + "\n".join(f"{j.name}\t{j.secs:.0f}초\trc={j.rc}" for j in jobs)
        + "\n",
        encoding="utf-8",
    )
    return 0 if not bad else 1


if __name__ == "__main__":
    try:
        code = main()
    except KeyboardInterrupt:
        print("\n시연을 멈췄다.")
        code = 130
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
    if not AUTO:
        try:
            input("\n  Enter 를 누르면 창을 닫는다 ")
        except EOFError:
            pass
    sys.exit(code)
