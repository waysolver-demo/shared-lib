"""Amounts are integer cents everywhere."""


def cents(amount: str) -> int:
    """'12.34' -> 1234."""
    units, _, fraction = amount.partition(".")
    return int(units) * 100 + int((fraction + "00")[:2])


def format_cents(value: int) -> str:
    """1234 -> '12.34'."""
    return f"{value // 100}.{value % 100:02d}"
