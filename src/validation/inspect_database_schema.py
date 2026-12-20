
"""Inspect the cleaned dataset before PostgreSQL schema design."""

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[2]

DATA_FILE = (
    ROOT
    / "data"
    / "processed"
    / "support_tickets_cleaned.parquet"
)

REPORT_DIR = ROOT / "reports" / "data_quality"
REPORT_FILE = REPORT_DIR / "database_schema_inspection.txt"


def main() -> None:
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Processed dataset not found: {DATA_FILE}"
        )

    print("Inspecting processed dataset...")

    df = pd.read_parquet(DATA_FILE)

    lines = [
        "POSTGRESQL DATABASE SCHEMA INSPECTION",
        "=" * 60,
        f"Rows: {len(df):,}",
        f"Columns: {len(df.columns)}",
        "",
        "COLUMN DETAILS",
        "-" * 60,
    ]

    for column in df.columns:
        lines.append(
            f"{column:<45} {str(df[column].dtype):<15} "
            f"Missing: {df[column].isna().sum():,}"
        )

    lines.extend([
        "",
        "CANDIDATE KEY CHECK",
        "-" * 60,
    ])

    if "ticket_id" in df.columns:
        lines.append(
            f"Unique ticket IDs: {df['ticket_id'].nunique():,}"
        )
        lines.append(
            f"Duplicate ticket IDs: "
            f"{df['ticket_id'].duplicated().sum():,}"
        )

    lines.extend([
        "",
        "CATEGORICAL COLUMN CARDINALITY",
        "-" * 60,
    ])

    for column in df.select_dtypes(
        include=["object", "category"]
    ).columns:
        lines.append(
            f"{column:<45} "
            f"{df[column].nunique(dropna=True):,} unique values"
        )

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    REPORT_FILE.write_text(
        "\n".join(lines),
        encoding="utf-8",
    )

    print("\nSchema inspection completed.")
    print(f"Report saved to: {REPORT_FILE}")


if __name__ == "__main__":
    main()
