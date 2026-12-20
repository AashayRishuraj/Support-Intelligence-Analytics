
"""Verify the cleaned customer support dataset."""

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[2]

RAW_FILE = ROOT / "data" / "raw" / "with_ai_train.parquet"
CLEAN_FILE = (
    ROOT
    / "data"
    / "processed"
    / "support_tickets_cleaned.parquet"
)


def main() -> None:
    print("Checking dataset files...")

    if not RAW_FILE.exists():
        raise FileNotFoundError(f"Raw dataset missing: {RAW_FILE}")

    if not CLEAN_FILE.exists():
        raise FileNotFoundError(
            f"Cleaned dataset missing: {CLEAN_FILE}"
        )

    raw = pd.read_parquet(RAW_FILE)
    cleaned = pd.read_parquet(CLEAN_FILE)

    print("\nROW AND COLUMN VERIFICATION")
    print("-" * 40)
    print(f"Raw rows: {len(raw):,}")
    print(f"Cleaned rows: {len(cleaned):,}")
    print(f"Raw columns: {len(raw.columns):,}")
    print(f"Cleaned columns: {len(cleaned.columns):,}")

    print("\nQUALITY FLAG VERIFICATION")
    print("-" * 40)

    flags = [
        column
        for column in cleaned.columns
        if column.endswith("_flag")
    ]

    for column in flags:
        print(f"{column}: {int(cleaned[column].sum()):,}")

    print("\nCHECK RESULTS")
    print("-" * 40)

    print(f"Same row count: {len(raw) == len(cleaned)}")
    print(
        "All original columns preserved: "
        f"{set(raw.columns).issubset(cleaned.columns)}"
    )
    print(f"Quality flags created: {len(flags)}")

    if len(raw) != len(cleaned):
        raise ValueError("Row count mismatch detected.")

    if not set(raw.columns).issubset(cleaned.columns):
        raise ValueError("Some original columns are missing.")

    if not flags:
        raise ValueError("No quality flags were created.")

    print("\nCLEANING VERIFICATION PASSED.")


if __name__ == "__main__":
    main()
