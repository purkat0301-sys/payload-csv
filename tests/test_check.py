from decimal import Decimal
from pathlib import Path
from payload_csv.payloads import PAYLOADS, normalize_type
from payload_csv.check import audit

EX = Path(__file__).resolve().parents[1] / "examples"


def test_payloads():
    assert PAYLOADS["20GP"] == Decimal("28200")
    assert PAYLOADS["40GP"] == Decimal("26700")
    assert PAYLOADS["40HC"] == Decimal("26500")
    assert PAYLOADS["45HC"] == Decimal("25600")
    assert normalize_type("40HQ") == "40HC"


def test_clean():
    findings, summary = audit(EX / "load-clean.csv")
    assert findings == []
    assert summary["containers"] == 1


def test_messy():
    findings, _ = audit(EX / "load.csv")
    codes = {f.code for f in findings}
    assert "over-payload" in codes
    assert "tight-payload" in codes
    assert "unknown-type" in codes
    over = [f for f in findings if f.code == "over-payload"][0]
    assert "28200" in over.message
