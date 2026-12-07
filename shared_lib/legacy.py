"""Helpers kept from the v1 platform. Some still run somewhere; which ones is the question."""

import csv
import io


def parse_legacy_id(raw: str) -> int:
    """A v1 id such as 'LEG-000123' -> 123."""
    prefix, _, digits = raw.partition("-")
    if prefix != "LEG" or not digits.isdigit():
        raise ValueError(f"not a legacy id: {raw!r}")
    return int(digits)


def yearly_tax_report(year: int, totals: dict[str, int]) -> str:
    """The April filing: one line per region, amounts in cents."""
    lines = [f"tax report {year}"]
    lines += [f"{region}: {amount}" for region, amount in sorted(totals.items())]
    return "\n".join(lines)


def old_export_csv(rows: list[dict[str, str]]) -> str:
    """The v1 CSV export, replaced by the JSON export."""
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=sorted(rows[0]) if rows else [])
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def format_v1_receipt(order_id: str, total_cents: int) -> str:
    """The v1 receipt line, from before receipts moved to the template service."""
    return f"RECEIPT {order_id} {total_cents // 100}.{total_cents % 100:02d}"
