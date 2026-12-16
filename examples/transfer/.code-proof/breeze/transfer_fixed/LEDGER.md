# transfer_fixed.py: ledger

## Approximations

| source | encoding | class |
|---|---|---|
| `bal: list[int]`, changed in place | global array `bal` of length `n`; the harness sets `n = len(bal)` | exact (`bal` is the only list; no aliasing) |
| `int` values, `+` and `-` | unbounded `Int` | exact |
| `bal[src] = bal[src] - amount` | `"bal" ⟦V "src"⟧ ::= A "bal" (V "src") - V "amount"`: read, then `List.set`; out of range faults | exact on `0 <= src < len(bal)` (Python's negative-index wrap lies outside `pre`) |
| `bal[dst] = bal[dst] + amount`, after the first store | `"bal" ⟦V "dst"⟧ ::= A "bal" (V "dst") + V "amount"`, second in sequence, so it reads the array the first store left | exact on `0 <= dst < len(bal)` |
| return value `None` | none: `transfer` is a procedure without `RETURN` | exact |
| no entry point | harness `main`: `CALL "transfer" [G "src_in", G "dst_in", G "amount_in"]` | exact |

## Spec

The same `spec` as the run of `transfer.py` (`../transfer/LEDGER.md`): same docstring, same sentences.

| conjunct | source |
|---|---|
| `pre`: `0 ≤ n`, `0 ≤ src_in < n`, `0 ≤ dst_in < n` | sentence 2 |
| `pre`: `0 ≤ amount_in ≤ bal[src_in]` | sentence 2 |
| `pre`: every `bal[k] ≥ 0` | sentence 2 |
| `post`: `sum(bal) afterwards = sum(bal) before` | sentence 3, "the sum of all balances is unchanged" |
| `post`: every `bal[k] ≥ 0` afterwards | sentence 3, "no balance is negative" |
| not assumed: `src ≠ dst` | sentence 2 does not require it |
| checks | the interpreter reproduces all three tests, and the input that refuted `transfer.py` (`[5, 0]`, `0`, `0`, `3`) now leaves `[5, 0]`; `pre` admits the first test's input; `post` accepts `[2, 3]` and `[5, 6, 0]` and rejects `[2, 0]`, `[5, 3]` and `[5, 6, 1]` |

## Native-run check

`difftest/run.sh` over the same 108 inputs as the first run (`difftest/cases.txt`, copied from `../transfer/difftest/`): 108 agreed, 0 disagreed, 0 failed to run; CPython 3.12.10 against the compiled interpreter `Program.exec`. Native faults observable: Python exceptions only; none occurred. On the encoding side `pre` and `post` hold on all 108. Run before the freeze.

## Compiles (budget 25 for `wp`)

| # | file | result |
|---|---|---|
| 1 | `Verify.lean` (encoding, spec, checks; no theorem yet) | no errors |
| 2 | `difftest/Run.lean` | no errors; 108 lines printed |
| 3 | `Verify.lean`, first attempt: `two_stores`, contract, body up to `wp_steps`, `main` up to `wp_call` | `two_stores` and `bodies` accepted; the body's postcondition and `main`'s `pre`/`post` left open (diagnostic: their goals printed) |
| 4 | body closed by `two_stores` after `wp_eval`; `main`'s `pre` and `post` | body accepted; `omega` failed on the two index bounds in `pre` (`↑(n.toNat)` taken as an unknown) |
| 5 | adds `↑n.toNat = n` (`Int.toNat_of_nonneg`) | same two bounds fail: `omega` read the `toNat` in that fact and in `hbal` differently |
| 6 | states `len(bal) = n` as one `Int` fact, drops `hbal` | no errors |

Compiles 3 to 6 changed only the region after the freeze (`--freeze` printed the recorded hash again after compile 6).

## Frozen

Ran `breeze-freeze` (`breeze_check.py --freeze`) after compiles 1 and 2 and before the first attempt at `transfer_ok`:

frozen: 361c338cf00a6d5697e51c2fc4d8a1fa9797c5ff96d736ef695dbbf1a17d32a3
