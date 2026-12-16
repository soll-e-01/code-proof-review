# spec_check

Plain Lean checks of the specs used in the breeze runs of `transfer`. This is not a breeze run: no ledger, no freeze, no `breeze_check.py`.

| theorem | statement | axioms |
|---|---|---|
| `TransferSpecCheck.noop_meets_spec1` | a `transfer` whose body is `SKIP` meets the spec of `../.code-proof/breeze/transfer_fixed/` (docstring sentences 2 and 3) | `propext`, `Quot.sound` |
| `TransferSpecCheck.noop_fails_spec2` | the same `transfer` does not meet the spec of `../.code-proof/breeze/transfer_fixed_spec2/` (sentences 1 to 3); witness `bal = [5, 0]`, `src = 0`, `dst = 1`, `amount = 3` | `propext`, `Quot.sound` |
| `TransferSpecCheckBuggy.buggy_fails_spec2` | the encoding of `transfer.py` (from `../.code-proof/breeze/transfer/`) does not meet that spec either; witness `bal = [5, 0]`, `src = 0`, `dst = 0`, `amount = 3`, the one that refuted it against the first spec | `propext`, `Quot.sound` |

`spec1` and `spec2` are copied word for word from the `spec` of the two runs' `Verify.lean`; the encoding in `TransferSpecCheckBuggy` is the one of the run `transfer`, line for line.

To check, from `.claude/skills/code-proof/breeze/lean` (Lean 4.35.0):

```sh
lake env lean <absolute path>/examples/transfer/spec_check/SpecGap.lean
```

The output is the three `#print axioms` lines and nothing else.

`transfer_noop.py` is the same do-nothing `transfer` in Python. Run against the three tests of `../tests.json` (from `examples/transfer`, CPython 3.12.10, 12-17 02:3x):

```sh
PYTHONPATH=spec_check python run_tests.py transfer_noop
```

it fails the first two tests and passes the third (`transfer_noop.py: 1 of 3 passed`). `transfer.py` and `transfer_fixed.py` pass all three. So the tests catch the do-nothing function that the first spec lets through, and the first spec refutes the buggy version that the tests let through.

The tests were written by the same agent that wrote both functions and planted the bug, and they were written so that the buggy version passes them: the only test with `src = dst` moves `amount = 0` (`../tests.json`). That the tests miss the bug follows from how this example was built; it is not a finding about tests in general.
