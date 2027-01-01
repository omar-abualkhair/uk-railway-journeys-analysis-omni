"""Profile every table in the cleaned UK Railway workbook.

Reads the sheets of 2_Data/UK_Railway_Cleaned (1).xlsx and prints, for each
table: rows, columns, duplicate rows, and every column that holds nulls with
its null count and share. Nothing is written back to the workbook.

Run from the repository root or from this folder:

    python 5_Analysis/profile_tables.py
    python profile_tables.py --file "path/to/another_workbook.xlsx"
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

DEFAULT_FILE = Path(__file__).resolve().parent.parent / "2_Data" / "UK_Railway_Cleaned (1).xlsx"


def profile(path: Path) -> None:
    sheets = pd.read_excel(path, sheet_name=None)
    print(f"File: {path.name}")
    print(f"Tables: {len(sheets)}")
    print()

    for name, df in sheets.items():
        rows = len(df)
        nulls = df.isna().sum()
        null_columns = {c: int(n) for c, n in nulls.items() if n > 0}

        print(name)
        print(f"  rows: {rows:,}   columns: {df.shape[1]}   duplicate rows: {int(df.duplicated().sum()):,}")
        if null_columns:
            print("  columns with nulls:")
            for column, count in sorted(null_columns.items(), key=lambda item: -item[1]):
                print(f"    {column}: {count:,} ({count / rows:.1%})")
        else:
            print("  columns with nulls: none")
        print()


def main() -> None:
    parser = argparse.ArgumentParser(description="Profile the cleaned UK Railway workbook.")
    parser.add_argument("--file", type=Path, default=DEFAULT_FILE, help="workbook to profile")
    args = parser.parse_args()

    if not args.file.exists():
        raise SystemExit(f"Workbook not found: {args.file}")

    profile(args.file)


if __name__ == "__main__":
    main()
