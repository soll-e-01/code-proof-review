# Input

## Function under test

The subject is `transfer(bal, src, dst, amount)` from `transfer.py`. It calls no other function.

- Original: `examples/transfer/transfer.py` in this project, sha256 `6315d2fe654e76810e0b3d1502cba4a336d6c3710c8915d2560a8265ba54c0ad`.
- The copy in this folder, `transfer.py`, has the same sha256: it is unchanged.
- The module is a constructed example written for this demonstration, not code taken from a real system.

```python
def transfer(bal, src, dst, amount):
    """Move `amount` from account `src` to account `dst`.

    Requires 0 <= src < len(bal), 0 <= dst < len(bal), 0 <= amount <= bal[src],
    and every balance non-negative.
    Afterwards the sum of all balances is unchanged and no balance is negative.
    """
    new_src = bal[src] - amount
    new_dst = bal[dst] + amount
    bal[src] = new_src
    bal[dst] = new_dst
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

All three pass on this source (`python run_tests.py` in `examples/transfer`: 3 of 3 passed).

## Inputs and outputs

- `bal`: a Python `list` of `int`, changed in place. The function returns `None`.
- `src`, `dst`, `amount`: Python `int`, unbounded.
- Lawful caller domain, from sentence 2: `0 <= src < len(bal)`, `0 <= dst < len(bal)`, `0 <= amount <= bal[src]`, every `bal[k] >= 0`.

## What the source leaves unspecified

- `src == dst`. Sentence 2 does not exclude it, and sentence 1 does not say the two accounts differ. This run reads sentence 3 as a promise for every input sentence 2 admits, `src == dst` included.
- Negative indices. Python would read `bal[-1]` as the last element; sentence 2 excludes negative indices, so they are outside the checked domain.
- Non-`int` values, and a `bal` shared with another thread: outside the checked domain.
- Failure behaviour: nothing is documented. Within the domain no operation can raise.
