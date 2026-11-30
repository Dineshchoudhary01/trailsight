from decimal import Decimal

from app.ingestion.schema import NormalisedTxn


def check_balances(
    txns: list[NormalisedTxn],
    opening_balance: Decimal | None = None,
    tol: Decimal = Decimal("0.01"),
) -> list[int]:
    """Statement ke order mein rows chahiye (sort mat karna).
    Return: mismatch wali rows ke index. Har txn ka balance_ok bhi set hota hai."""
    prev = opening_balance
    bad: list[int] = []
    for i, t in enumerate(txns):
        if t.balance is None:
            prev = None  # chain toot gayi
            continue
        if prev is not None:
            expected = prev + t.amount if t.type == "CREDIT" else prev - t.amount
            t.balance_ok = abs(expected - t.balance) <= tol
            if not t.balance_ok:
                bad.append(i)
        prev = t.balance  # statement ka balance maanke aage chalo, error cascade nahi hota
    return bad