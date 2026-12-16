# transfer — breeze lane: no bug found in the encoding

For every input that the docstring's sentence 2 admits, `src == dst` included, the encoded `transfer` raises no fault, moves `amount` from `bal[src]` to `bal[dst]` and leaves every other balance and the length of the list as they were; the total is unchanged and no balance is negative. This is a theorem about the encoding of `transfer_fixed.py`, under the exact correspondence recorded in `LEDGER.md`; it does not certify the Python source, and it says nothing about termination (trivial here: no loop).

This run exists because the spec of `../transfer_fixed/` stated only sentences 2 and 3 of the docstring. Sentence 1 ("Move `amount` from account `src` to account `dst`") was left out without a ledger row, so that spec also holds for a `transfer` that changes nothing. `examples/transfer/spec_check/SpecGap.lean` checks this in Lean: a `transfer` whose body is `SKIP` meets that spec and fails this one.

## What was checked

- **Property**: afterwards `bal[k] = bal[k] − (amount if k = src) + (amount if k = dst)` for every index `k` and the length is unchanged (sentence 1); the sum of all balances is unchanged and no balance is negative (sentence 3). For `src == dst` the account loses `amount` and gains it back.
- **Inputs**: `main` calls `transfer(src_in, dst_in, amount_in)` on a global `bal` of length `n`; `pre` is sentence 2 (`0 ≤ src_in < n`, `0 ≤ dst_in < n`, `0 ≤ amount_in ≤ bal[src_in]`, every balance `≥ 0`). `src_in = dst_in` is admitted.
- **Not checked**: termination; negative indices, non-`int` values and concurrent callers, all outside `pre`.
- **Native-run check**: the same 108 paired inputs as the two earlier runs (65 boundary, 3 past 2^63, 40 random within `pre`): 108 agreed, 0 disagreed, 0 failed to run; CPython 3.12.10 against the compiled interpreter `Program.exec`. Native faults observable: Python exceptions only; none occurred. `pre` and this run's `post` hold on all 108.
- **Approximations**: the encoding is the one of `../transfer_fixed/`, row for row; every ledger row is exact on the domain of `pre`; there are no over, under or divergent rows.

## How the proof goes

- `transferSpec`, a `Contract.void`, restates sentence 2 for one call (`Requires`) and sentences 1 and 3 from `bal` before to `bal` after (`Ensures`, four conjuncts: sum, non-negativity, length, and the value at every index).
- `body_transfer` walks the two stores with `wp_steps`, as in `../transfer_fixed/`. What remains is `Ensures` on the list the two stores leave.
- `two_stores` proves that on any list. Sum, non-negativity and length go as before (`LHL.Lib.sum_set`, `LHL.Lib.getD_set`, `length_set`). For the value at index `k`, a step inside `two_stores` (`hget1`) gives the entry after the first store; the proof then splits on `k = dst` and `k = src` and closes each case with `omega`.
- `transfer_ok` follows from `holds_of_specs`, as before.

## Evidence

`Verify.lean`, theorem `transfer_ok`, about the encoding. `breeze_check.py`: `PASS transfer_ok (wp proof)`. Axioms: `propext`, `Classical.choice`, `Quot.sound` (the audit's line: `breeze-audit: OK [Classical.choice, Quot.sound, propext]`), the three the checker allows.

The checker is the skill's own script (code-proof 0.3.0, skill commit `92ed6607`), unedited. On this Windows PC it runs through `tools/breeze_win.py`, which replaces only its process handling (a Windows Job Object instead of `os.killpg`).

Freeze hash `68e0b839cccc6648fb938afbebdd4c9bffae8ed5d0fc19eabbdf7b5670fd2072`, taken before the first attempt at `transfer_ok`; `--freeze` printed the same hash after the last compile. No freeze was corrected.

Compiles: 5 of 25 (`Verify.lean` four times, `difftest/Run.lean` once; see `LEDGER.md`), plus one `breeze_check.py` run, `PASS`.

## Trust

| what | basis |
|---|---|
| the encoding | agent-written (Claude Opus 5.5 in Claude Code, following the skill's `BREEZE.md`); correspondence, restrictions and informal-spec mapping in `LEDGER.md` |
| the spec | agent-written from the docstring; every conjunct has a ledger row naming its sentence |
| the verdict | Lean 4.35.0 kernel through the skill's unedited `breeze_check.py` (compile, then audit of the statement, the frozen definitions and the axioms) |
| the Lean lemmas used | `LHL` as pinned by the skill (`sum_set`, `getD_set`, `length_set`, the `WpD` rules and `holds_of_specs`); `two_stores`, `body_transfer`, `bodies` are this run's own and checked with it |
