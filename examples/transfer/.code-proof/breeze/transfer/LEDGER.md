# transfer.py: ledger

## Approximations

| source | encoding | class |
|---|---|---|
| `bal: list[int]`, changed in place | global array `bal` of length `n`; the harness sets `n = len(bal)` | exact (`bal` is the only list; no aliasing) |
| `int` values, `+` and `-` | unbounded `Int` | exact |
| reads `bal[src]`, `bal[dst]` | `A "bal" (V "src")`, `A "bal" (V "dst")`; a read out of range faults | exact on `0 <= i < len(bal)` (Python's negative-index wrap lies outside `pre`) |
| stores `bal[src] = …`, `bal[dst] = …` | `"bal" ⟦V "src"⟧ ::= …` (`List.set`); a store out of range faults | exact on the same domain |
| locals `new_src`, `new_dst` and the statement order | locals of the same names, same order: both reads before both stores | exact |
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
| not assumed: `src ≠ dst` | sentence 2 does not require it (`INPUT.md`) |
| checks | the interpreter reproduces all three tests; `pre` admits the first test's input; `post` accepts `[2, 3]` and `[5, 6, 0]` and rejects `[2, 0]` (money lost), `[5, 3]` (money created) and `[5, 6, 1]` |

## Native-run check

`difftest/run.sh` (encoding: `difftest/Run.lean`, compiled interpreter `Program.exec`; native: `difftest/driver.py` on `transfer.py`, CPython 3.12, no flags) over the 108 inputs of `difftest/cases.txt`: 65 boundary inputs (every account pair, amounts 0, 1 and the whole balance, lists of length 1 to 3), 3 inputs past 2^63, and 40 random inputs within `pre` (`random.Random(0)`, `make_cases.py`).

Result: 108 agreed, 0 disagreed, 0 failed to run. Native faults observable: Python exceptions only; none occurred on either side. On the encoding side `post` fails on 38 of the 108 inputs, and those 38 are exactly the inputs with `src == dst` and `amount > 0`.

The comparison ran after the freeze below; it changed nothing in the frozen region.

## Compiles (budget 25 for `wp`)

| # | file | result |
|---|---|---|
| 1 | `Verify.lean` (encoding, spec, checks and `transfer_not_ok`) | no errors |
| 2 | `difftest/Run.lean` | no errors; 108 lines printed |

`breeze_check.py` compiles of its own are the verdict, not attempts; they are listed in `REPORT.md`.

## Frozen

The encoding, the spec, the checks and the refutation were written in one sitting and compiled together (compile 1). `breeze-freeze` was taken right after that compile, before the checker ran; the frozen region has not changed since. The procedure's order (freeze, then attempt the theorem) was therefore not kept for this file; no failed attempt preceded the freeze, so no proof could have shaped the spec. The run of the fixed version (`../transfer_fixed/`) keeps the order.

frozen: 30ca40ce02be2cab5c138f7cccedb5f01d6edee32954fc73b013af432f35b67a
