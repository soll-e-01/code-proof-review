"""A `transfer` that does nothing: the Python twin of the `SKIP` body in `SpecGap.lean`.

It exists only to run the tests of `../tests.json` against it, from `examples/transfer`:

    PYTHONPATH=spec_check python run_tests.py transfer_noop

`SpecGap.lean` shows that the same do-nothing function meets the spec of the breeze runs
`transfer` and `transfer_fixed` (docstring sentences 2 and 3) and fails the spec of
`transfer_fixed_spec2` (sentences 1 to 3).
"""


def transfer(bal, src, dst, amount):
    """Leave every balance as it was."""
    return None
