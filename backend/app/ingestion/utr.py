import re
from dataclasses import dataclass

CHANNEL_PATTERNS = [
    ("UPI", re.compile(r"UPI[/-](?:(?:CR|DR)[/-])?(\d{12})", re.I)),
    ("IMPS", re.compile(r"IMPS[/-](?:(?:CR|DR)[/-])?(\d{12})", re.I)),
    ("NEFT", re.compile(r"NEFT[/-]([A-Z]{4}[A-Z0-9]{10,14})", re.I)),
    ("RTGS", re.compile(r"RTGS[/-]([A-Z]{4}[A-Z0-9]{10,14})", re.I)),
]
GENERIC_12 = re.compile(r"(?<!\d)(\d{12})(?!\d)")
VPA_RE = re.compile(r"[\w.\-]{2,}@[A-Za-z]{2,}")
_SKIP = {"UPI", "IMPS", "NEFT", "RTGS", "CR", "DR"}


@dataclass
class RefInfo:
    utr: str | None = None
    channel: str | None = None
    vpa: str | None = None
    counterparty: str | None = None


def _guess_counterparty(text: str) -> str | None:
    parts = text.split("/") if "/" in text else text.split("-")
    for p in parts:
        p = p.strip()
        if not p or p.upper() in _SKIP or "@" in p:
            continue
        if re.fullmatch(r"[A-Z0-9]{10,}", p, re.I) and any(c.isdigit() for c in p):
            continue  # ye reference number hai, naam nahi
        return p
    return None


def extract_reference(narration: str | None) -> RefInfo:
    text = (narration or "").strip()
    if not text:
        return RefInfo()

    info = RefInfo()
    for channel, rx in CHANNEL_PATTERNS:
        m = rx.search(text)
        if m:
            info.channel = channel
            info.utr = m.group(1).upper()
            info.counterparty = _guess_counterparty(text)
            break
    else:
        m = GENERIC_12.search(text)
        if m:
            info.utr = m.group(1)

    v = VPA_RE.search(text)
    if v:
        info.vpa = v.group(0)
    return info