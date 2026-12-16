"""Run the tests of tests.json against transfer.py, or against the module named.

    python run_tests.py                 # transfer.py
    python run_tests.py transfer_fixed  # transfer_fixed.py

Prints one line per test; exits 0 when every test passes, 1 otherwise.
"""

import ast
import importlib
import json
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
name = sys.argv[1] if len(sys.argv) > 1 else "transfer"
transfer = importlib.import_module(name).transfer

tests = json.loads((here / "tests.json").read_text())
total = len(tests)
failed = 0
for t in tests:
    call = t["call"]
    bal, src, dst, amount = ast.literal_eval(call[call.index("(") :])
    transfer(bal, src, dst, amount)
    ok = bal == t["expected_bal"]
    failed += not ok
    print(f"{'pass' if ok else 'FAIL'}  {call}  -> {bal}  (expected {t['expected_bal']})")
print(f"{name}.py: {total - failed} of {total} passed")
sys.exit(1 if failed else 0)
