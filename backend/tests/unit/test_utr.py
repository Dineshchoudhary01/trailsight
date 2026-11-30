from app.ingestion.utr import extract_reference


def test_upi_with_vpa():
    r = extract_reference("UPI/412698530147/Ravi Traders/ravi@okhdfc")
    assert r.utr == "412698530147"
    assert r.channel == "UPI"
    assert r.vpa == "ravi@okhdfc"
    assert r.counterparty == "Ravi Traders"


def test_imps():
    r = extract_reference("IMPS/412698530201/MEENA ENTERPRISES")
    assert r.utr == "412698530201"
    assert r.channel == "IMPS"
    assert r.counterparty == "MEENA ENTERPRISES"


def test_neft():
    r = extract_reference("NEFT-SBIN52026110212345-GUPTA SERVICES")
    assert r.utr == "SBIN52026110212345"
    assert r.channel == "NEFT"
    assert r.counterparty == "GUPTA SERVICES"


def test_generic_12_digit():
    r = extract_reference("TRANSFER 412698530233 TO S KUMAR")
    assert r.utr == "412698530233"
    assert r.channel is None


def test_no_reference():
    r = extract_reference("ATM WDL 0553")
    assert r.utr is None
    assert r.channel is None