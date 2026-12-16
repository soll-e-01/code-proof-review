# Input

## Function under test

The subject is `transfer(bal, src, dst, amount)` from `transfer_fixed.py`. It calls no other function.

- Original: `examples/transfer/transfer_fixed.py` in this project, sha256 `9764391278302f427f1c1471d2fe95ae9a8b880045f82846b5790e0d208f00a7`.
- The copy in this folder, `transfer_fixed.py`, has the same sha256: it is unchanged.
- The module is a constructed example written for this demonstration, not code taken from a real system. It differs from `transfer.py` (run `../transfer/`) only in its body: each balance is stored from its current value.

```python
def transfer(bal, src, dst, amount):
    """Move `amount` from account `src` to account `dst`.

    Requires 0 <= src < len(bal), 0 <= dst < len(bal), 0 <= amount <= bal[src],
    and every balance non-negative.
    Afterwards the sum of all balances is unchanged and no balance is negative.
    """
    bal[src] = bal[src] - amount
    bal[dst] = bal[dst] + amount
```

## Informal specification, one sentence at a time

1. "Move `amount` from account `src` to account `dst`."
2. "Requires 0 <= src < len(bal), 0 <= dst < len(bal), 0 <= amount <= bal[src], and every balance non-negative."
3. "Afterwards the sum of all balances is unchanged and no balance is negative."

## Tests (`tests.json`)

| call | expected `bal` afterwards |
|---|---|
| `transfer([5, 0], 0, 1, 3)` | `[2, 3]` |
| `transfer([4, 6, 1], 2, 0, 1)` | `[5, 6, 0]` |
| `transfer([7], 0, 0, 0)` | `[7]` |

All three pass on this source (`python run_tests.py transfer_fixed` in `examples/transfer`: 3 of 3 passed).

## Inputs and outputs

- `bal`: a Python `list` of `int`, changed in place. The function returns `None`.
- `src`, `dst`, `amount`: Python `int`, unbounded.
- Lawful caller domain, from sentence 2: `0 <= src < len(bal)`, `0 <= dst < len(bal)`, `0 <= amount <= bal[src]`, every `bal[k] >= 0`.

## What the source leaves unspecified

- `src == dst`: admitted by sentence 2, as in the first run; sentence 3 is read as a promise for it too.
- Negative indices, non-`int` values, a `bal` shared with another thread: outside the checked domain.
- Failure behaviour: nothing is documented. Within the domain no operation can raise.
