"""Native driver for the native-run check: transfer_fixed.py on every case of cases.txt.
Prints `[case] => [bal afterwards]`, or `=> FAULT` if the call raises."""

import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from transfer_fixed import transfer  # noqa: E402

for line in (here / "cases.txt").read_text().splitlines():
    if line.startswith("#"):
        continue
    xs = [int(t) for t in line.split()]
    n = xs[0]
    bal = xs[1 : 1 + n]
    s, d, m = xs[1 + n :]
    try:
        transfer(bal, s, d, m)
        res = "[" + " ".join(map(str, bal)) + "]"
    except Exception:  # any native fault is one outcome here
        res = "FAULT"
    print(f"[{' '.join(map(str, xs))}] => {res}")
