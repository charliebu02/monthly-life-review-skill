#!/usr/bin/env python3
"""Zero-dependency Timelog CSV parser with exact cross-midnight splitting.

Reads continuous time-block exports (Start, Duration in minutes, Event Type)
and computes monthly totals, daily averages, and day-by-day coverage.

Usage:
  python3 parse_timelog.py --file export.csv --month 2026-10
"""

import argparse
import csv
import sys
from collections import defaultdict
from datetime import datetime, timedelta


DATETIME_FORMATS = (
    "%Y-%m-%d %H:%M:%S",
    "%Y-%m-%d %H:%M",
    "%Y/%m/%d %H:%M:%S",
    "%Y/%m/%d %H:%M",
    "%Y-%m-%dT%H:%M:%S",
)


def parse_dt(raw: str) -> datetime:
    raw = raw.strip()
    for fmt in DATETIME_FORMATS:
        try:
            return datetime.strptime(raw, fmt)
        except ValueError:
            continue
    raise ValueError(f"Unrecognized timestamp format: {raw!r}")


def split_across_midnight(start: datetime, duration_min: float) -> list[tuple[str, float]]:
    """Split a duration (in minutes) cleanly across 00:00 boundaries."""
    slices = []
    cur = start
    remaining = duration_min
    while remaining > 1e-9:
        next_midnight = (cur + timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
        to_midnight = (next_midnight - cur).total_seconds() / 60.0
        chunk = min(remaining, to_midnight)
        slices.append((cur.strftime("%Y-%m-%d"), chunk))
        cur = next_midnight
        remaining -= chunk
    return slices


def fmt_hm(minutes: float) -> str:
    total_m = int(round(minutes))
    h, m = divmod(total_m, 60)
    return f"{h}h{m:02d}m"


def main() -> None:
    parser = argparse.ArgumentParser(description="Parse Timelog CSV with midnight splitting.")
    parser.add_argument("--file", required=True, help="Path to Timelog CSV export")
    parser.add_argument("--month", required=True, help="Target month in YYYY-MM format")
    args = parser.parse_args()

    by_day_cat = defaultdict(lambda: defaultdict(float))
    by_cat_total = defaultdict(float)
    raw_rows = 0

    with open(args.file, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            raw_rows += 1
            start_raw = (row.get("Start") or row.get("start") or "").strip()
            dur_raw = (row.get("Duration") or row.get("duration") or "0").strip()
            cat = (row.get("Event Type") or row.get("event_type") or "unknown").strip()
            if not start_raw:
                continue
            start_dt = parse_dt(start_raw)
            duration = float(dur_raw)
            for day_str, mins in split_across_midnight(start_dt, duration):
                if day_str.startswith(args.month):
                    by_day_cat[day_str][cat] += mins
                    by_cat_total[cat] += mins

    days_logged = sorted(by_day_cat.keys())
    num_days = len(days_logged)
    total_mins = sum(by_cat_total.values())

    print(f"Parsed {raw_rows} total rows from {args.file}")
    print(f"\n=== {args.month} Time Summary ({num_days} logged days, {total_mins / 60:.1f}h total) ===")
    if num_days == 0:
        print("No records found for target month.")
        return

    for cat, mins in sorted(by_cat_total.items(), key=lambda x: -x[1]):
        daily_avg = mins / num_days
        pct = (mins / total_mins * 100) if total_mins else 0.0
        print(f"  {cat:<16} : {mins / 60:6.1f}h total | {fmt_hm(daily_avg):>7}/day | {pct:5.1f}%")

    # Flag days whose logged total deviates from 1440m by > 5m
    non_full = [
        (d, sum(cats.values()))
        for d, cats in sorted(by_day_cat.items())
        if abs(sum(cats.values()) - 1440.0) > 5.0
    ]
    if non_full:
        print(f"\nDays deviating from 24h ({len(non_full)}):")
        for d, m in non_full:
            print(f"  {d}: {m:.1f}m ({m / 60:.2f}h)")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)
