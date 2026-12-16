# transfer_fixed.py with sentence 1 in the spec: ledger

## Approximations

The encoding is the one of `../transfer_fixed/`, row for row.

| source | encoding | class |
|---|---|---|
| `bal: list[int]`, changed in place | global array `bal` of length `n`; the harness sets `n = len(bal)` | exact (`bal` is the only list; no aliasing) |
| `int` values, `+` and `-` | unbounded `Int` | exact |
| `bal[src] = bal[src] - amount` | `"bal" ⟦V "src"⟧ ::= A "bal" (V "src") - V "amount"`: read, then `List.set`; out of range faults | exact on `0 <= src < len(bal)` (Python's negative-index wrap lies outside `pre`) |
| `bal[dst] = bal[dst] + amount`, after the first store | `"bal" ⟦V "dst"⟧ ::= A "bal" (V "dst") + V "amount"`, second in sequence, so it reads the array the first store left | exact on `0 <= dst < len(bal)` |
| return value `None` | none: `transfer` is a procedure without `RETURN` | exact |
| no entry point | harness `main`: `CALL "transfer" [G "src_in", G "dst_in", G "amount_in"]` | exact |

## Spec

| conjunct | source |
|---|---|
| `pre`: `0 ≤ n`, `0 ≤ src_in < n`, `0 ≤ dst_in < n` | sentence 2 |
| `pre`: `0 ≤ amount_in ≤ bal[src_in]` | sentence 2 |
| `pre`: every `bal[k] ≥ 0` | sentence 2 |
| `post`: `sum(bal) afterwards = sum(bal) before` | sentence 3, "the sum of all balances is unchanged" |
| `post`: every `bal[k] ≥ 0` afterwards | sentence 3, "no balance is negative" |
| `post`: `len(bal)` unchanged | sentence 1 read as naming the only change |
| `post`: for every `k < len(bal)`, `bal[k]` afterwards `= bal[k] − (amount if k = src) + (amount if k = dst)` | sentence 1, "Move `amount` from account `src` to account `dst`"; every other account unchanged |
| reading for `src = dst` | the account loses `amount` and gains it back: no net change (agrees with the third test and with sentence 3) |
| not assumed: `src ≠ dst` | sentence 2 does not require it |
| checks | the interpreter reproduces all three tests and leaves `[5, 0]` for `[5, 0]`, `0`, `0`, `3`; `post` accepts `[2, 3]`, `[5, 6, 0]`, `[7]` and `[5, 0]` for the same-account input; it rejects `[5, 0]` for the first test (nothing moved, accepted by the spec of `../transfer_fixed/`), `[2, 0]`, `[5, 3]`, `[3, 2]`, `[5, 6, 1]`, and `[8, 0]` for the same-account input |

What changed against `../transfer_fixed/`: that run's spec stated sentences 2 and 3 and left sentence 1 out without a ledger row. Its `post` holds for a `bal` that nothing changed, so a `transfer` that does nothing would meet it. The last two `post` rows above are new; the rest is the same.

## Native-run check

`difftest/run.sh` over the same 108 inputs as the two earlier runs (`difftest/cases.txt`, copied from `../transfer_fixed/difftest/`), with `difftest/Run.lean` carrying this run's `spec`: 108 agreed, 0 disagreed, 0 failed to run; CPython 3.12.10 against the compiled interpreter `Program.exec`. Native faults observable: Python exceptions only; none occurred. On the encoding side `pre` and `post` hold on all 108. Run after the spec was written and before the freeze.

Refutation was attempted through these 108 runs of the interpreter (boundary, beyond-64-bit and random inputs within `pre`): none violates `post`, so the proof was attempted next. No separate Lean refutation was tried.

## Compiles (budget 25 for `wp`)

| # | file | result |
|---|---|---|
| 1 | `Verify.lean` (encoding, spec, checks; no theorem yet) | no errors |
| 2 | `difftest/Run.lean` | no errors; 108 lines printed |
| 3 | `Verify.lean` with `Requires`, `Ensures`, `two_stores`, `body_transfer`, `transfer_ok` | errors: in `hget1`, `simp [hk, ← hk, hs]` reached the maximum recursion depth; in the pointwise case split, `omega` was left goals with an unreduced `if True` |
| 4 | `Verify.lean`: `hget1` by `rw [if_pos ⟨hk, hs⟩, if_pos hk]` and `rw [if_neg …, if_neg hk]`; the case split rewrites `(k : Int) = s` to `s.toNat = k` (`e1`, `e2`) and closes with `simp only [… ite_true, ite_false] at ha hb' ⊢ <;> omega` | no errors; warnings only (deprecated `if_pos`/`if_neg` names, unused `simp` arguments) |
| 5 | `Verify.lean`, unchanged, compiled again because the output of 4 was cut at 50 lines before the end | no errors |

Then `breeze_check.py` once (through `tools/breeze_win.py`): `PASS transfer_ok (wp proof)`, `breeze-audit: OK [Classical.choice, Quot.sound, propext]`. `--freeze` after the last compile printed the hash below again.

## Frozen

Ran `breeze-freeze` (`breeze_check.py --freeze`, through `tools/breeze_win.py`) after compiles 1 and 2 and before the first attempt at `transfer_ok`:

frozen: 68e0b839cccc6648fb938afbebdd4c9bffae8ed5d0fc19eabbdf7b5670fd2072
