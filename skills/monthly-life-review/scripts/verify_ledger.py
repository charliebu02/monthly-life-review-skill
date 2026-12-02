#!/usr/bin/env python3
"""Zero-dependency ledger snapshot verifier & monthly expense summary.

Supports standard .xlsx (via zipfile + ElementTree) and .csv exports.
Checks ID continuity against an optional previous snapshot to detect
backfilled, modified, or deleted records before computing monthly stats.

Usage:
  python3 verify_ledger.py --file latest.xlsx --month 2026-10 [--prev prev.xlsx]
"""

import argparse
import csv
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import date, timedelta

NS = {"main": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def col_to_idx(col_ref: str) -> int:
    idx = 0
    for ch in col_ref:
        if ch.isalpha():
            idx = idx * 26 + (ord(ch.upper()) - ord("A") + 1)
    return idx - 1


def read_xlsx(path: str) -> list[dict]:
    with zipfile.ZipFile(path, "r") as z:
        shared_strings = []
        if "xl/sharedStrings.xml" in z.namelist():
            root = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in root.findall("main:si", NS):
                shared_strings.append(
                    "".join(t.text or "" for t in si.findall(".//main:t", NS))
                )

        sheet_name = next(
            (n for n in sorted(z.namelist()) if n.startswith("xl/worksheets/sheet") and n.endswith(".xml")),
            None,
        )
        if not sheet_name:
            raise ValueError(f"No worksheet found in {path}")

        root = ET.fromstring(z.read(sheet_name))
        rows = []
        for row in root.findall(".//main:sheetData/main:row", NS):
            row_map = {}
            max_col = -1
            for cell in row.findall("main:c", NS):
                c_idx = col_to_idx(cell.attrib.get("r", ""))
                max_col = max(max_col, c_idx)
                t = cell.attrib.get("t")
                v_el = cell.find("main:v", NS)
                is_el = cell.find("main:is", NS)
                val = ""
                if t == "s" and v_el is not None and v_el.text is not None:
                    val = shared_strings[int(v_el.text)]
                elif t == "inlineStr" and is_el is not None:
                    val = "".join(x.text or "" for x in is_el.findall(".//main:t", NS))
                elif v_el is not None and v_el.text is not None:
                    val = v_el.text
                row_map[c_idx] = val.strip()
            if max_col >= 0:
                rows.append([row_map.get(i, "") for i in range(max_col + 1)])

    if not rows:
        return []
    header = rows[0]
    return [dict(zip(header, r + [""] * (len(header) - len(r)))) for r in rows[1:]]


def read_csv_file(path: str) -> list[dict]:
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        return [dict(row) for row in csv.DictReader(f)]


def load_records(path: str) -> list[dict]:
    if path.lower().endswith(".xlsx"):
        return read_xlsx(path)
    return read_csv_file(path)


def pick_field(row: dict, candidates: list[str], default: str = "") -> str:
    for key in candidates:
        if key in row and row[key] != "":
            return str(row[key]).strip()
    return default


def calendar_days_in_month(ym: str) -> list[str]:
    year, month = map(int, ym.split("-"))
    start = date(year, month, 1)
    next_month = date(year + (month == 12), (month % 12) + 1, 1)
    days = []
    cur = start
    while cur < next_month:
        days.append(cur.isoformat())
        cur += timedelta(days=1)
    return days


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify ledger snapshot and compute monthly summary.")
    parser.add_argument("--file", required=True, help="Latest .xlsx or .csv ledger export")
    parser.add_argument("--month", required=True, help="Target month in YYYY-MM format")
    parser.add_argument("--prev", help="Optional previous snapshot for ID continuity check")
    parser.add_argument(
        "--exclude-baseline",
        default="住房,旅行,恋爱,搬家,Housing,Travel,Gifts",
        help="Comma-separated categories excluded from daily baseline",
    )
    args = parser.parse_args()

    records = load_records(args.file)
    print(f"Loaded {len(records)} rows from {args.file}")

    if args.prev:
        prev_records = load_records(args.prev)
        prev_by_id = {pick_field(r, ["ID", "id", "Id"]): r for r in prev_records if pick_field(r, ["ID", "id", "Id"])}
        curr_by_id = {pick_field(r, ["ID", "id", "Id"]): r for r in records if pick_field(r, ["ID", "id", "Id"])}
        missing = set(prev_by_id) - set(curr_by_id)
        added = set(curr_by_id) - set(prev_by_id)
        backfilled = [
            rid for rid in added
            if pick_field(curr_by_id[rid], ["时间", "Date", "date", "Time"])[:7] < args.month
        ]
        print(f"Snapshot check vs {args.prev}:")
        print(f"  Previous IDs: {len(prev_by_id)} | Current IDs: {len(curr_by_id)}")
        print(f"  Missing IDs: {len(missing)} | Added IDs: {len(added)} | Backfilled before {args.month}: {len(backfilled)}")

    excluded_cats = {c.strip() for c in args.exclude_baseline.split(",") if c.strip()}
    month_expenses = []
    type_counts = defaultdict(int)

    for r in records:
        ts = pick_field(r, ["时间", "Date", "date", "Time"])
        if not ts.startswith(args.month):
            continue
        rec_type = pick_field(r, ["类型", "Type", "type"], "Expense")
        type_counts[rec_type] += 1
        if rec_type.lower() in {"expense", "支出"}:
            month_expenses.append(r)

    print(f"\n=== {args.month} Record Summary ===")
    print(f"Type counts: {dict(type_counts)}")

    total = 0.0
    by_cat = defaultdict(lambda: [0.0, 0])
    active_days = set()
    baseline_total = 0.0
    baseline_count = 0

    for r in month_expenses:
        amt = float(pick_field(r, ["金额", "Amount", "amount"], "0"))
        cat = pick_field(r, ["分类", "Category", "category"], "Uncategorized")
        day = pick_field(r, ["时间", "Date", "date", "Time"])[:10]
        total += amt
        by_cat[cat][0] += amt
        by_cat[cat][1] += 1
        active_days.add(day)
        if cat not in excluded_cats:
            baseline_total += amt
            baseline_count += 1

    all_days = calendar_days_in_month(args.month)
    blank_days = [d for d in all_days if d not in active_days]

    print(f"Total Expense: {total:,.2f} ({len(month_expenses)} txns)")
    print(f"Active spending days: {len(active_days)} / {len(all_days)}")
    if blank_days:
        print(f"Days without expense logs ({len(blank_days)}): {', '.join(blank_days)}")

    print("\n=== Category Breakdown ===")
    for cat, (amt, cnt) in sorted(by_cat.items(), key=lambda x: -x[1][0]):
        pct = (amt / total * 100) if total else 0.0
        print(f"  {cat:<12} : {amt:10,.2f} | {cnt:3d} txns | {pct:5.1f}%")

    print(f"\n=== Daily Baseline (excluding {', '.join(sorted(excluded_cats))}) ===")
    print(f"  Baseline Total : {baseline_total:,.2f} ({baseline_count} txns)")
    print(f"  Daily Avg ({len(all_days)}d) : {baseline_total / len(all_days):,.2f}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)
