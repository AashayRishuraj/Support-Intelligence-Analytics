
from pathlib import Path
import pandas as pd


# ============================================================
# PROJECT: Customer Support Intelligence & Operations
# FILE: exploratory_data_analysis.py
# PURPOSE: Initial Exploratory Data Analysis
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "support_tickets_cleaned.parquet"
)

REPORT_DIR = PROJECT_ROOT / "reports" / "analysis"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

REPORT_PATH = REPORT_DIR / "eda_dataset_overview.txt"


def load_dataset(file_path: Path) -> pd.DataFrame:
    """Load the cleaned support ticket dataset."""

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    print("Loading cleaned dataset...")

    df = pd.read_parquet(file_path)

    print("Dataset loaded successfully.")

    return df


def generate_dataset_overview(df: pd.DataFrame) -> str:
    """Generate a comprehensive initial dataset overview."""

    report = []

    report.append("=" * 70)
    report.append("CUSTOMER SUPPORT DATASET - EDA OVERVIEW")
    report.append("=" * 70)

    report.append("\n1. DATASET DIMENSIONS")
    report.append("-" * 70)
    report.append(f"Total rows: {df.shape[0]:,}")
    report.append(f"Total columns: {df.shape[1]:,}")

    report.append("\n2. DATA TYPES")
    report.append("-" * 70)
    report.append(
        df.dtypes.to_string()
    )

    report.append("\n3. MISSING VALUE ANALYSIS")
    report.append("-" * 70)

    missing = df.isnull().sum()
    missing_percentage = (
        missing / len(df) * 100
    )

    missing_report = pd.DataFrame({
        "Missing_Count": missing,
        "Missing_Percentage": missing_percentage
    })

    missing_report = missing_report[
        missing_report["Missing_Count"] > 0
    ].sort_values(
        by="Missing_Count",
        ascending=False
    )

    if missing_report.empty:
        report.append("No missing values found.")
    else:
        report.append(
            missing_report.to_string(
                float_format=lambda x: f"{x:.2f}"
            )
        )

    report.append("\n4. DUPLICATE ANALYSIS")
    report.append("-" * 70)

    report.append(
        f"Fully duplicated rows: {df.duplicated().sum():,}"
    )

    if "ticket_id" in df.columns:
        report.append(
            "Duplicate ticket IDs: "
            f"{df['ticket_id'].duplicated().sum():,}"
        )

    report.append("\n5. NUMERICAL SUMMARY")
    report.append("-" * 70)

    numeric_summary = df.describe(
        include="number"
    ).T

    report.append(
        numeric_summary.to_string(
            float_format=lambda x: f"{x:.2f}"
        )
    )

    report.append("\n6. CATEGORICAL SUMMARY")
    report.append("-" * 70)

    categorical_columns = df.select_dtypes(
        include=["object", "category"]
    ).columns

    for column in categorical_columns:

        report.append(f"\nColumn: {column}")
        report.append(
            f"Unique values: {df[column].nunique(dropna=True):,}"
        )

        report.append(
            "Top 10 values:\n"
            + df[column].value_counts(
                dropna=False
            ).head(10).to_string()
        )

    report.append("\n7. DATASET MEMORY USAGE")
    report.append("-" * 70)

    memory_mb = (
        df.memory_usage(deep=True).sum()
        / (1024 ** 2)
    )

    report.append(
        f"Memory usage: {memory_mb:.2f} MB"
    )

    report.append("\n8. DATASET TIME RANGE")
    report.append("-" * 70)

    if "created_at" in df.columns:

        report.append(
            f"Earliest ticket: {df['created_at'].min()}"
        )

        report.append(
            f"Latest ticket: {df['created_at'].max()}"
        )

    report.append("\n" + "=" * 70)
    report.append("END OF INITIAL EDA REPORT")
    report.append("=" * 70)

    return "\n".join(report)


def main():

    print("=" * 60)
    print("CUSTOMER SUPPORT EDA STARTED")
    print("=" * 60)

    df = load_dataset(DATA_PATH)

    report = generate_dataset_overview(df)

    with open(
        REPORT_PATH,
        "w",
        encoding="utf-8"
    ) as file:
        file.write(report)

    print("\nEDA overview generated successfully.")

    print(f"\nReport saved at:\n{REPORT_PATH}")

    print("\nDataset dimensions:")
    print(f"Rows: {df.shape[0]:,}")
    print(f"Columns: {df.shape[1]:,}")

    print("\nEDA INITIAL ANALYSIS COMPLETED.")


if __name__ == "__main__":
    main()
