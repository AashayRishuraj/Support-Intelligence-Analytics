
"""
Clean and prepare the customer support ticket dataset.

Input:
    data/raw/with_ai_train.parquet

Outputs:
    data/processed/support_tickets_cleaned.parquet
    reports/data_quality/cleaning_summary.txt

The original dataset is never modified.
"""

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = ROOT / "data" / "raw" / "with_ai_train.parquet"

OUTPUT_DIR = ROOT / "data" / "processed"
REPORT_DIR = ROOT / "reports" / "data_quality"

OUTPUT_FILE = OUTPUT_DIR / "support_tickets_cleaned.parquet"
REPORT_FILE = REPORT_DIR / "cleaning_summary.txt"


TIMESTAMP_COLUMNS = [
    "created_at",
    "first_response_at",
    "first_resolved_at",
    "resolved_at",
    "closed_at",
]

DURATION_COLUMNS = [
    "resolution_time_hours",
    "resolution_wallclock_hours",
    "first_response_time_hours",
    "paused_hours",
]


def create_directories() -> None:
    """Create output directories if they do not exist."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)


def load_data() -> pd.DataFrame:
    """Load the original dataset."""
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {INPUT_FILE}"
        )

    print("Loading original dataset...")

    df = pd.read_parquet(INPUT_FILE)

    print(f"Loaded {len(df):,} rows.")
    print(f"Loaded {len(df.columns)} columns.")

    return df


def clean_timestamps(df: pd.DataFrame) -> None:
    """Convert available timestamp columns and flag invalid values."""
    for column in TIMESTAMP_COLUMNS:
        if column not in df.columns:
            continue

        original_non_missing = df[column].notna()

        converted = pd.to_datetime(
            df[column],
            errors="coerce",
            utc=True,
        )

        df[f"{column}_invalid_flag"] = (
            original_non_missing & converted.isna()
        )

        df[column] = converted


def create_quality_flags(df: pd.DataFrame) -> None:
    """Add flags for important data-quality issues."""

    # Flag negative duration values.
    for column in DURATION_COLUMNS:
        if column not in df.columns:
            continue

        df[f"{column}_negative_flag"] = df[column] < 0

    # Flag resolution timestamps occurring before ticket creation.
    if {"created_at", "resolved_at"}.issubset(df.columns):
        df["resolved_before_created_flag"] = (
            df["resolved_at"] < df["created_at"]
        )

    if {"created_at", "closed_at"}.issubset(df.columns):
        df["closed_before_created_flag"] = (
            df["closed_at"] < df["created_at"]
        )

    if {"created_at", "first_resolved_at"}.issubset(df.columns):
        df["first_resolved_before_created_flag"] = (
            df["first_resolved_at"] < df["created_at"]
        )

    # Flag missing customer satisfaction scores.
    if "customer_satisfaction_score" in df.columns:
        df["csat_missing_flag"] = (
            df["customer_satisfaction_score"].isna()
        )

    # Flag missing resolution information.
    resolution_columns = [
        "resolved_at",
        "resolution_time_hours",
        "resolution_wallclock_hours",
    ]

    available_columns = [
        column
        for column in resolution_columns
        if column in df.columns
    ]

    if available_columns:
        df["resolution_information_missing_flag"] = (
            df[available_columns].isna().any(axis=1)
        )


def generate_report(df: pd.DataFrame) -> None:
    """Generate a summary of the cleaned dataset and quality flags."""

    lines = [
        "CUSTOMER SUPPORT DATA CLEANING SUMMARY",
        "=" * 50,
        "",
        f"Total rows: {len(df):,}",
        f"Total columns: {len(df.columns):,}",
        "",
        "MISSING VALUES",
        "-" * 50,
    ]

    missing = df.isna().sum()
    missing = missing[missing > 0].sort_values(ascending=False)

    if missing.empty:
        lines.append("No missing values found.")
    else:
        for column, count in missing.items():
            percentage = count / len(df) * 100
            lines.append(
                f"{column}: {count:,} ({percentage:.2f}%)"
            )

    lines.extend([
        "",
        "QUALITY FLAGS",
        "-" * 50,
    ])

    flag_columns = [
        column
        for column in df.columns
        if column.endswith("_flag")
    ]

    for column in flag_columns:
        count = int(df[column].sum())
        percentage = count / len(df) * 100

        lines.append(
            f"{column}: {count:,} ({percentage:.2f}%)"
        )

    lines.extend([
        "",
        "CLEANING POLICIES",
        "-" * 50,
        "Original records were not intentionally deleted.",
        "Missing values were not automatically imputed.",
        "Negative durations were flagged, not corrected.",
        "Timestamp inconsistencies were flagged.",
        "Original SLA fields were preserved.",
        "Customer information was not removed in this stage.",
        "The source dataset is synthetic.",
    ])

    REPORT_FILE.write_text(
        "\n".join(lines),
        encoding="utf-8",
    )


def main() -> None:
    """Run the complete cleaning pipeline."""
    create_directories()

    df = load_data()

    print("Cleaning timestamp columns...")
    clean_timestamps(df)

    print("Creating data-quality flags...")
    create_quality_flags(df)

    print("Saving processed dataset...")
    df.to_parquet(
        OUTPUT_FILE,
        index=False,
        engine="pyarrow",
    )

    print("Generating cleaning report...")
    generate_report(df)

    print("\nCLEANING PIPELINE COMPLETED")
    print(f"Processed dataset: {OUTPUT_FILE}")
    print(f"Cleaning report: {REPORT_FILE}")


if __name__ == "__main__":
    main()
