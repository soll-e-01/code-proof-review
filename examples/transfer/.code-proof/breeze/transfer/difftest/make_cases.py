"""Write cases.txt for the native-run check: boundary inputs within `pre`, three
inputs beyond 64 bits, then 40 random inputs within `pre` (random.Random(0)).
One case per line: n bal_0 ... bal_{n-1} src dst amount, with n = len(bal)."""

import random
from pathlib import Path

cases: list[list[int]] = []


def add(bal: list[int], s: int, d: int, m: int) -> None:
    assert 0 <= s < len(bal) and 0 <= d < len(bal) and 0 <= m <= bal[s]
    assert all(b >= 0 for b in bal)
    cases.append([len(bal), *bal, s, d, m])


# Every account pair, amounts 0, 1 and the whole balance, on short lists.
for bal in ([0], [1], [5], [0, 0], [0, 5], [5, 0], [3, 3], [1, 0, 2], [0, 0, 0]):
    for s in range(len(bal)):
        for d in range(len(bal)):
            for m in sorted({0, 1, bal[s]}):
                if m <= bal[s]:
                    add(bal, s, d, m)

# Python int has no width: values past 2^63.
big = 2**63 - 1
add([big, big], 0, 1, big)
add([big, 0], 0, 0, big)
add([2**64, 1], 0, 1, 2**64)

rng = random.Random(0)
for _ in range(40):
    n = rng.randint(1, 5)
    bal = [rng.randint(0, 100) for _ in range(n)]
    s, d = rng.randrange(n), rng.randrange(n)
    add(bal, s, d, rng.randint(0, bal[s]))

head = (
    "# boundary inputs, 3 beyond 64 bits, then 40 random inputs within pre "
    "(random.Random(0)); one case per line: n bal... src dst amount"
)
text = "\n".join([head, *(" ".join(map(str, c)) for c in cases)]) + "\n"
Path(__file__).with_name("cases.txt").write_text(text, newline="\n")
print(len(cases), "cases")
