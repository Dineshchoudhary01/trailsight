from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, Field


class NormalisedTxn(BaseModel):
    ts: datetime  # hamesha timezone-aware UTC
    tz_original: str = "Asia/Kolkata"
    type: Literal["DEBIT", "CREDIT"]
    amount: Decimal = Field(gt=0)
    balance: Decimal | None = None
    counterparty: str | None = None
    counterparty_acct: str | None = None
    utr: str | None = None
    narration: str | None = None
    source_file: str | None = None
    raw: dict = Field(default_factory=dict)  # original row, evidence ke liye
    balance_ok: bool | None = None


class ParsedStatement(BaseModel):
    account_ref: str
    holder: str | None = None
    transactions: list[NormalisedTxn]
    warnings: list[str] = Field(default_factory=list)