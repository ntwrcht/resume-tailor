#!/usr/bin/env python3
"""Append or update one row in the application tracker.

Uses openpyxl to write Resume/Applications/ApplicationTracker.xlsx when available;
falls back to ApplicationTracker.csv otherwise (never fails silently). A row is
matched — and updated in place — by (Company, Role); otherwise it is appended.

Update semantics: only the fields you pass are changed. Omitted fields keep their
existing value, so `--status Screen` on an existing row will NOT wipe the resume
file or JD link recorded earlier.

Usage:
    python3 track.py --company Google --role "Senior PM" --category ProductManagement \
        --resume Nguyen_PM_Google_Jan2024.pdf --status Applied --jd https://...
    python3 track.py --company Google --role "Senior PM" --status Screen   # merge-update
"""
import argparse
import csv
import os
from datetime import date

COLUMNS = [
    "Date", "Company", "Role", "Category", "Resume file",
    "Cover letter file", "JD link", "Status", "Next action", "Notes",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Log an application to the tracker.")
    parser.add_argument("--root", default=".", help="Directory containing Resume/ (default: cwd)")
    parser.add_argument("--company", required=True)
    # All optional fields default to None so we can tell "not passed" from "set to empty".
    parser.add_argument("--role", default=None)
    parser.add_argument("--category", default=None)
    parser.add_argument("--resume", default=None)
    parser.add_argument("--cover", default=None)
    parser.add_argument("--jd", default=None)
    parser.add_argument("--status", default=None)
    parser.add_argument("--next", dest="next_action", default=None)
    parser.add_argument("--notes", default=None)
    parser.add_argument("--date", default=None)
    return parser.parse_args()


def incoming(a: argparse.Namespace) -> list:
    """Values aligned to COLUMNS; None means 'not provided'."""
    return [a.date, a.company, a.role, a.category, a.resume,
            a.cover, a.jd, a.status, a.next_action, a.notes]


def new_row(values: list) -> list:
    """Fill a brand-new row: sensible defaults for Date/Status, '' elsewhere."""
    row = list(values)
    if row[0] is None:                       # Date
        row[0] = date.today().strftime("%Y-%m-%d")
    if row[7] is None:                       # Status
        row[7] = "Applied"
    return ["" if v is None else v for v in row]


IDENTITY = (1, 2)  # Company, Role


def merge_row(old: list, values: list) -> list:
    """Keep the old value wherever the incoming value is None (not provided).

    Company/Role are the match key and --company is required, so they are never
    None on an update. Since key() matches them case-insensitively, keep the
    stored spelling: `--company northwind` must not rewrite `Northwind`.
    """
    old = old + [""] * (len(COLUMNS) - len(old))
    merged = [o if v is None else v for o, v in zip(old, values)]
    for i in IDENTITY:
        if old[i]:
            merged[i] = old[i]
    return merged


def key(company, role) -> tuple:
    return (str(company or "").strip().lower(), str(role or "").strip().lower())


def update_xlsx(path: str, values: list) -> str:
    from openpyxl import Workbook, load_workbook

    if os.path.exists(path):
        wb = load_workbook(path)
        ws = wb.active
    else:
        wb = Workbook()
        ws = wb.active
        ws.title = "Applications"
        ws.append(COLUMNS)

    target = key(values[1], values[2])
    for cells in ws.iter_rows(min_row=2):
        if key(cells[1].value, cells[2].value) == target:
            merged = merge_row([c.value for c in cells], values)
            for cell, value in zip(cells, merged):
                cell.value = value
            wb.save(path)
            return "updated"

    ws.append(new_row(values))
    wb.save(path)
    return "appended"


def update_csv(path: str, values: list) -> str:
    rows = []
    if os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as fh:
            data = list(csv.reader(fh))
        rows = data[1:] if data else []

    target = key(values[1], values[2])
    for row in rows:
        if key(row[1] if len(row) > 1 else "", row[2] if len(row) > 2 else "") == target:
            row[:] = merge_row(row, values)
            action = "updated"
            break
    else:
        rows.append(new_row(values))
        action = "appended"

    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(COLUMNS)
        writer.writerows(rows)
    return action


def main() -> None:
    args = parse_args()
    values = incoming(args)
    app_dir = os.path.join(os.path.abspath(args.root), "Resume", "Applications")
    os.makedirs(app_dir, exist_ok=True)

    try:
        import openpyxl  # noqa: F401
    except ImportError:
        path = os.path.join(app_dir, "ApplicationTracker.csv")
        action = update_csv(path, values)
        print(f"openpyxl not installed - {action} row in {path} (pip install openpyxl for .xlsx)")
        return

    path = os.path.join(app_dir, "ApplicationTracker.xlsx")
    action = update_xlsx(path, values)
    print(f"{action} row in {path}")


if __name__ == "__main__":
    main()
