# transfer — breeze lane: bug confirmed

When the source and the destination are the same account, `transfer` adds `amount` to that account instead of leaving it as it was, so the total of all balances grows by `amount`. The docstring admits that input and promises an unchanged total. The checked refutation is about the encoding; the native replay shows the same behaviour in the unchanged Python source.

## Witness

- Call: `transfer([5, 0], 0, 0, 3)`.
- Claimed violation: afterwards `bal == [8, 0]`, so the sum goes from 5 to 8, against sentence 3 of the docstring ("the sum of all balances is unchanged"). The function reads `bal[src]` and `bal[dst]` before it stores either. With `src == dst`, the second store (`bal[dst] = 5 + 3`) overwrites the first (`bal[src] = 5 - 3`).
- Legality: every condition of sentence 2 holds (`0 <= 0 < 2` for both indices, `0 <= 3 <= 5`, balances `5` and `0`). Nothing in the docstring excludes `src == dst`. The entry is the module's only function.
- Replay: `python -X utf8 tools/breeze_win.py replay <run folder>`, which runs the skill's `breeze_replay.py` unedited (see Evidence), on `transfer.py` with sha256 `6315d2fe654e76810e0b3d1502cba4a336d6c3710c8915d2560a8265ba54c0ad`, CPython 3.12.10. Output: `replay.py: REPRODUCED`, "transfer([5, 0], 0, 0, 3) leaves bal = [8, 0]: the sum goes from 5 to 8", `breeze-replay: REPRODUCED`.
- Execution boundary: the function has no I/O, network or file effects; it ran on this PC on scratch lists only.
- Remaining uncertainty: none for this input; the behaviour is deterministic.

## What was checked

- **Property**: afterwards the total of all balances is unchanged and no balance is negative (sentence 3), for every input that sentence 2 admits.
- **Inputs**: `main` calls `transfer(src_in, dst_in, amount_in)` on a global `bal` of length `n`. `pre` is sentence 2: `0 ≤ src_in < n`, `0 ≤ dst_in < n`, `0 ≤ amount_in ≤ bal[src_in]`, every balance `≥ 0`. `src_in = dst_in` is admitted.
- **Not checked**: termination (trivial here: no loop, one call); negative indices, non-`int` values and concurrent callers, all outside `pre`.
- **Native-run check**: 108 paired inputs (65 boundary, 3 past 2^63, 40 random within `pre`): 108 agreed, 0 disagreed, 0 failed to run. CPython 3.12.10 against the compiled interpreter `Program.exec`. Native faults observable: Python exceptions only; none occurred. `post` fails on 38 of the 108, exactly those with `src == dst` and `amount > 0`.
- **Approximations**: every ledger row is exact on the domain of `pre`; there are no over, under or divergent rows.
- **Tests**: the three tests of `tests.json` pass on this source, and the interpreter reproduces all three. None of them has `src == dst` with `amount > 0`.

## Fix

**Not applied** to the code under check, and **not covered by this run's theorem**. Store each balance from its current value, so that the second store sees the first:

```python
bal[src] = bal[src] - amount
bal[dst] = bal[dst] + amount
```

This variant is `examples/transfer/transfer_fixed.py`, a separate file with its own run (`../transfer_fixed/`).

## Evidence

`Verify.lean`, theorem `transfer_not_ok`, about the encoding. `breeze_check.py`: `PASS transfer_not_ok (wp refutation)`. Axioms: `propext`, `Quot.sound` (the audit's line: `breeze-audit: OK [Quot.sound, propext]`).

The checker and the replayer are the skill's own scripts (code-proof 0.3.0, skill commit `92ed6607`), unedited. On this Windows PC they run through `tools/breeze_win.py`, which replaces only their process handling: a Windows Job Object instead of `os.killpg`, and no core-file limit (see that file).

Freeze hash `30ca40ce02be2cab5c138f7cccedb5f01d6edee32954fc73b013af432f35b67a`. It was taken after the first compile rather than before the refutation was written (see `LEDGER.md`, Frozen); the frozen region has not changed since.

Compiles: 2 of 25 (`Verify.lean` once, `difftest/Run.lean` once), plus two `breeze_check.py` runs, both `PASS`.

## Trust

| what | basis |
|---|---|
| the encoding | agent-written (Claude Opus 5.5 in Claude Code, following the skill's `BREEZE.md`); correspondence, restrictions and informal-spec mapping in `LEDGER.md` |
| the verdict | Lean 4.35.0 kernel through the skill's unedited `breeze_check.py` (compile, then audit of the statement, the frozen definitions and the axioms) |
| the replay | CPython 3.12.10 on the unchanged source (sha256 above) |


## Later note (2026-12-17)

The spec of this run also left out sentence 1 of the docstring without a ledger row (see `../transfer_fixed_spec2/`). The verdict does not depend on it: the witness breaks sentence 3, and `examples/transfer/spec_check/SpecGap.lean` checks in Lean that the same encoding with the same witness also fails the spec that includes sentence 1 (`buggy_fails_spec2`). Nothing above this note was changed.
