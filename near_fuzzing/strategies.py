from __future__ import annotations
import itertools
from decimal import Decimal

try:
    from hypothesis import strategies as st
except Exception:  # usable fallback for projects without Hypothesis installed yet
    st = None

def account_ids():
    if st is None:
        return ["alice.near", "bob.testnet", "a" * 64]
    label = st.text("abcdefghijklmnopqrstuvwxyz0123456789_-", min_size=2, max_size=24).filter(lambda s: not s.startswith("-") and not s.endswith("-"))
    return st.builds(lambda a, b: f"{a}.{b}", label, st.sampled_from(["near", "testnet"]))

def yocto_amounts(max_near: int = 1_000_000):
    if st is None:
        return [0, 1, 10**24, max_near * 10**24]
    return st.integers(min_value=0, max_value=max_near * 10**24)

def actions():
    if st is None:
        return [{"type": "FunctionCall", "method_name": "ft_transfer", "deposit": "1"}]
    return st.fixed_dictionaries({
        "type": st.sampled_from(["FunctionCall", "Transfer", "Stake"]),
        "method_name": st.text("abcdefghijklmnopqrstuvwxyz_", min_size=1, max_size=32),
        "deposit": st.integers(min_value=0, max_value=10**24).map(str),
    })

def deterministic_cases():
    for account, amount in itertools.product(["alice.near", "bob.testnet"], [0, 1, 10**24]):
        yield {"account_id": account, "yocto": amount, "near": Decimal(amount) / Decimal(10**24)}
