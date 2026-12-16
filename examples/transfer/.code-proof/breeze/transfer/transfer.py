"""Account transfer used as a worked example for the code-proof skill (breeze lane).

This file is the code under check. It is a constructed example, not taken from a
real system.
"""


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
