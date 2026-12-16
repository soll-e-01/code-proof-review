"""The witness of Verify.lean, natively: transfer([5, 0], 0, 0, 3).

The input is legal under the docstring's "Requires" sentence: 0 <= src < len(bal),
0 <= dst < len(bal), 0 <= amount <= bal[src], every balance non-negative. The
docstring promises that the sum of all balances is unchanged.
Exits 42 when the sum changes, 0 when it does not (`breeze_replay.py`).
"""

import sys

from transfer import transfer

bal = [5, 0]
before = sum(bal)
transfer(bal, 0, 0, 3)
after = sum(bal)
print(f"transfer([5, 0], 0, 0, 3) leaves bal = {bal}: the sum goes from {before} to {after}")
sys.exit(42 if after != before else 0)
