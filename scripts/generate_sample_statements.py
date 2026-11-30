from datetime import datetime
from pathlib import Path

from openpyxl import Workbook

OUT = Path(__file__).resolve().parents[1] / "sample-data" / "statements"
OUT.mkdir(parents=True, exist_ok=True)


def build(rows, opening):
    """rows: (hour, minute, 'CR'/'DR', amount, narration). Balance khud nikalta hai."""
    out, bal = [], opening
    for h, m, kind, amt, narr in rows:
        bal = bal + amt if kind == "CR" else bal - amt
        out.append((datetime(2026, 11, 2, h, m), kind, amt, bal, narr))
    return out


def start(holder, acct, opening, header):
    wb = Workbook()
    ws = wb.active
    ws.title = "Statement"
    ws.append(["Account Holder:", holder])
    ws.append(["Account No:", acct])
    ws.append(["Statement Period:", "01/11/2026 to 30/11/2026"])
    ws.append(["Opening Balance:", opening])
    ws.append([])
    ws.append(header)
    return wb, ws


def bank_a(path, holder, acct, opening, rows):
    wb, ws = start(holder, acct, opening, [
        "Txn Date", "Txn Time", "Narration",
        "Withdrawal Amt.", "Deposit Amt.", "Closing Balance",
    ])
    for ts, kind, amt, bal, narr in build(rows, opening):
        ws.append([
            ts.strftime("%d/%m/%Y"), ts.strftime("%H:%M:%S"), narr,
            amt if kind == "DR" else None, amt if kind == "CR" else None, bal,
        ])
    wb.save(path)


def bank_b(path, holder, acct, opening, rows):
    wb, ws = start(holder, acct, opening, [
        "Date", "Description", "Debit", "Credit", "Balance",
    ])
    for ts, kind, amt, bal, narr in build(rows, opening):
        ws.append([
            ts.strftime("%d-%b-%Y %H:%M:%S"), narr,
            amt if kind == "DR" else None, amt if kind == "CR" else None, bal,
        ])
    wb.save(path)


def bank_c(path, holder, acct, opening, rows):
    wb, ws = start(holder, acct, opening, [
        "Value Date", "Particulars", "Amount", "Dr/Cr", "Balance",
    ])
    for ts, kind, amt, bal, narr in build(rows, opening):
        ws.append([ts.strftime("%Y-%m-%d %H:%M"), narr, amt, kind, bal])
    wb.save(path)


A1 = [
    (14, 2, "CR", 185000, "UPI/412698530147/Victim Sharma/victim@okaxis"),
    (14, 9, "DR", 90000, "IMPS/412698530201/MEENA ENTERPRISES"),
    (14, 11, "DR", 94500, "IMPS/412698530233/S KUMAR"),
]
A2 = [
    (14, 9, "CR", 90000, "IMPS/412698530201/RAVI TRADERS"),
    (14, 30, "DR", 89000, "NEFT-SBIN52026110212345-GUPTA SERVICES"),
]
A3 = [
    (14, 11, "CR", 94500, "IMPS/412698530233/RAVI TRADERS"),
    (14, 40, "DR", 50000, "UPI/412698530761/R SINGH/rsingh@ybl"),
    (15, 5, "DR", 44000, "ATM WDL 0553 JAIPUR"),
]

bank_a(OUT / "bank_a_acct_4421.xlsx", "Ravi Traders", "XXXXXX4421", 1200, A1)
bank_b(OUT / "bank_b_acct_7710.xlsx", "Meena Enterprises", "XXXXXX7710", 800, A2)
bank_c(OUT / "bank_c_acct_3095.xlsx", "S Kumar", "XXXXXX3095", 2500, A3)

print("Created 3 files in", OUT)