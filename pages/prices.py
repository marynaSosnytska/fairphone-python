"""Helper for comparing prices."""

import re


def to_number(price: str) -> float:
    """Reads a price as the shop shows it: "€ 699", "€ 1.299,00" or "£589.00"."""
    amount = re.sub(r"[^\d.,]", "", price)
    cents = "00"
    if re.search(r"[.,]\d\d$", amount):
        amount, cents = amount[:-3], amount[-2:]
    return float(re.sub(r"\D", "", amount) + "." + cents)
