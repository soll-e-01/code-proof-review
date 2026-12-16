# transfer — breeze lane: no bug found in the encoding

For every input that the docstring's sentence 2 admits, `src == dst` included, the encoded `transfer` raises no fault and leaves a list whose total equals the total before and whose entries are all non-negative. This is a theorem about the encoding of `transfer_fixed.py`, under the exact correspondence recorded in `LEDGER.md`; it does not certify the Python source, and it says nothing about termination (trivial here: no loop).

## What was checked

- **Property**: afterwards the sum of all balances is unchanged and no balance is negative (sentence 3), for every input sentence 2 admits. The `spec` is the same definition as in the run of `transfer.py` (`../transfer/`), which that run refuted.
- **Inputs**: `main` calls `transfer(src_in, dst_in, amount_in)` on a global `bal` of length `n`; `pre` is sentence 2 (`0 ≤ src_in < n`, `0 ≤ dst_in < n`, `0 ≤ amount_in ≤ bal[src_in]`, every balance `≥ 0`). `src_in = dst_in` is admitted.
- **Not checked**: termination; negative indices, non-`int` values and concurrent callers, all outside `pre`.
- **Native-run check**: the same 108 paired inputs as the first run (65 boundary, 3 past 2^63, 40 random within `pre`): 108 agreed, 0 disagreed, 0 failed to run; CPython 3.12.10 against the compiled interpreter `Program.exec`. Native faults observable: Python exceptions only; none occurred. `pre` and `post` hold on all 108.
- **Approximations**: every ledger row is exact on the domain of `pre`; there are no over, under or divergent rows.
- **Tests**: the three tests of `tests.json` pass on this source, and the interpreter reproduces them. The input that refuted `transfer.py`, `([5, 0], 0, 0, 3)`, now leaves `[5, 0]`.

## How the proof goes

- `transferSpec`, a `Contract.void`, restates sentence 2 for one call (`Requires`) and sentence 3 from `bal` before to `bal` after (`Ensures`).
- `body_transfer` walks the two stores with `wp_steps`. Each store's bounds follow from `0 ≤ src < len(bal)` and `0 ≤ dst < len(bal)`; for the second, because the first store leaves the length unchanged. What remains is `Ensures` on the list the two stores leave.
- `two_stores` proves that on any list. The first store lowers the total by `amount` and the second raises it by `amount` (`LHL.Lib.sum_set` twice). The second store reads the value the first left (`LHL.Lib.getD_set`), so with `src == dst` it adds `amount` back to `bal[src] - amount`; no entry goes below zero, because `amount ≤ bal[src]` and every balance starts non-negative.
- `transfer_ok` follows from `holds_of_specs`. `main`'s arguments meet `Requires` because `len(bal) = n` in every entry state, and `Ensures` is `spec.post` for whatever list the call leaves.

## Evidence

`Verify.lean`, theorem `transfer_ok`, about the encoding. `breeze_check.py`: `PASS transfer_ok (wp proof)`. Axioms: `propext`, `Classical.choice`, `Quot.sound` (the audit's line: `breeze-audit: OK [Classical.choice, Quot.sound, propext]`), the three the checker allows.

The checker is the skill's own script (code-proof 0.3.0, skill commit `92ed6607`), unedited. On this Windows PC it runs through `tools/breeze_win.py`, which replaces only its process handling (a Windows Job Object instead of `os.killpg`).

Freeze hash `361c338cf00a6d5697e51c2fc4d8a1fa9797c5ff96d736ef695dbbf1a17d32a3`, taken before the first attempt at `transfer_ok`; `--freeze` printed the same hash after the last compile. No freeze was corrected.

Compiles: 6 of 25 (`Verify.lean` five times, `difftest/Run.lean` once; see `LEDGER.md`), plus one `breeze_check.py` run, `PASS`.

## Trust

| what | basis |
|---|---|
| the encoding | agent-written (Claude Opus 5.5 in Claude Code, following the skill's `BREEZE.md`); correspondence, restrictions and informal-spec mapping in `LEDGER.md` |
| the verdict | Lean 4.35.0 kernel through the skill's unedited `breeze_check.py` (compile, then audit of the statement, the frozen definitions and the axioms) |
| the Lean lemmas used | `LHL` as pinned by the skill (`sum_set`, `getD_set`, `length_set`, the `WpD` rules and `holds_of_specs`); `two_stores`, `body_transfer`, `bodies` are this run's own and checked with it |


## Later note (2026-12-17)

The spec of this run states sentences 2 and 3 of the docstring only; sentence 1 ("Move `amount` from account `src` to account `dst`") has no conjunct and no ledger row. That `post` also holds when nothing changes: `examples/transfer/spec_check/SpecGap.lean` proves in Lean that a `transfer` whose body is `SKIP` meets it. The theorem above is still what it says, about sentences 2 and 3. `../transfer_fixed_spec2/` repeats the run with sentence 1 in the spec: `PASS transfer_ok (wp proof)`. Nothing above this note was changed.
