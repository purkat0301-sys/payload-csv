"""Planning payloads for common dry containers, in kilograms."""
from __future__ import annotations

from decimal import Decimal

# Industry-typical planning payloads (kg), not a measurement of any one box.
# Figures assume a common 30,480 kg maximum gross mass minus a typical tare
# (20GP ~2,280 kg, 40GP ~3,780 kg, 40HC ~3,980 kg, 45HC ~4,880 kg). Confirm
# the actual box with the carrier or the equipment interchange receipt.
PAYLOADS: dict[str, Decimal] = {
    "20GP": Decimal("28200"),
    "40GP": Decimal("26700"),
    "40HC": Decimal("26500"),
    "45HC": Decimal("25600"),
}

ALIASES: dict[str, str] = {
    "20GP": "20GP",
    "20ST": "20GP",
    "20STD": "20GP",
    "20DRY": "20GP",
    "20DV": "20GP",
    "20FT": "20GP",
    "20'": "20GP",
    "20": "20GP",
    "40GP": "40GP",
    "40ST": "40GP",
    "40STD": "40GP",
    "40DRY": "40GP",
    "40DV": "40GP",
    "40FT": "40GP",
    "40'": "40GP",
    "40": "40GP",
    "40HC": "40HC",
    "40HQ": "40HC",
    "40HCUBE": "40HC",
    "40HIGHCUBE": "40HC",
    "45HC": "45HC",
    "45HQ": "45HC",
    "45HIGHCUBE": "45HC",
    "45FT": "45HC",
}


def normalize_type(raw: str) -> str | None:
    token = raw.strip().upper().replace(" ", "").replace("-", "").replace(".", "")
    if token in ALIASES:
        return ALIASES[token]
    return None
