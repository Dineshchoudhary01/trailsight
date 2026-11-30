from datetime import datetime, timezone
from decimal import Decimal as D

from app.ingestion.balance_check import check_balances
from app.ingestion.schema import NormalisedTxn


def tx(kind, amount, balance):
    return NormalisedTxn(
        ts=datetime(2026, 11, 2, 8, 32, tzinfo=timezone.utc),
        type=kind,
        amount=D(amount),
        balance=D(balance),
    )


def test_consistent_balances():
    txns = [tx("CREDIT", "1000", "6000"), tx("DEBIT", "500", "5500")]
    assert check_balances(txns, opening_balance=D("5000")) == []
    assert all(t.balance_ok for t in txns)


def test_mismatch_is_flagged():
    txns = [tx("CREDIT", "1000", "6000"), tx("DEBIT", "500", "5400")]
    assert check_balances(txns, opening_balance=D("5000")) == [1]
    assert txns[1].balance_ok is False