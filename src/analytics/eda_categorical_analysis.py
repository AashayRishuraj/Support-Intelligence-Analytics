
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


# ============================================================
# PROJECT: Customer Support Intelligence & Operations
# FILE: eda_categorical_analysis.py
# PURPOSE: Univariate Categorical Analysis
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "support_tickets_cleaned.parquet"
)

FIGURE_DIR = PROJECT_ROOT / "reports" / "figures"
REPORT_DIR = PROJECT_ROOT / "reports" / "analysis"

FIGURE_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

CATEGORICAL_COLUMNS = [
    "category",
    "priority",
    "status",
    "channel",
    "product",
    "region",
    "customer_segment",
]


def load_dataset():
    """Load the cleaned dataset."""

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    print("Loading dataset...")
    df = pd.read_parquet(DATA_PATH)

    print(f"Loaded {len(df):,} records.")

    return df


def validate_columns(df):
    """Check that all required columns exist."""

    missing_columns = [
        column
        for column in CATEGORICAL_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )


def create_distribution_chart(df, column):
    """Create and save a categorical distribution chart."""

    counts = (
        df[column]
        .fillna("Missing")
        .value_counts()
        .sort_values(ascending=True)
    )

    total = counts.sum()

    fig, ax = plt.subplots(figsize=(11, 6))

    bars = ax.barh(
        counts.index.astype(str),
        counts.values
    )

    ax.set_title(
        f"Ticket Distribution by {column.replace('_', ' ').title()}",
        fontsize=15,
        fontweight="bold",
        pad=15
    )

    ax.set_xlabel("Number of Tickets", fontsize=11)
    ax.set_ylabel(
        column.replace("_", " ").title(),
        fontsize=11
    )

    ax.grid(
        axis="x",
        linestyle="--",
        alpha=0.3
    )

    ax.set_axisbelow(True)

    for bar, value in zip(bars, counts.values):

        percentage = value / total * 100

        ax.text(
            value,
            bar.get_y() + bar.get_height() / 2,
            f"  {value:,} ({percentage:.1f}%)",
            va="center",
            fontsize=9
        )

    ax.margins(x=0.25)

    plt.tight_layout()

    filename = f"{column}_distribution.png"

    output_path = FIGURE_DIR / filename

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)

    print(f"Saved chart: {output_path}")


def generate_distribution_report(df):

    report = []

    report.append("=" * 70)
    report.append("CATEGORICAL DISTRIBUTION ANALYSIS")
    report.append("=" * 70)

    for column in CATEGORICAL_COLUMNS:

        counts = (
            df[column]
            .fillna("Missing")
            .value_counts()
        )

        percentages = (
            counts / len(df) * 100
        )

        report.append(f"\nCATEGORY: {column.upper()}")
        report.append("-" * 70)

        distribution = pd.DataFrame({
            "Ticket_Count": counts,
            "Percentage": percentages
        })

        report.append(
            distribution.to_string(
                float_format=lambda x: f"{x:.2f}"
            )
        )

        create_distribution_chart(df, column)

    report.append("\n" + "=" * 70)
    report.append("END OF CATEGORICAL ANALYSIS")
    report.append("=" * 70)

    report_path = (
        REPORT_DIR
        / "eda_categorical_distribution.txt"
    )

    report_path.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

    print(f"\nReport saved: {report_path}")


def main():

    print("=" * 60)
    print("CATEGORICAL EDA STARTED")
    print("=" * 60)

    df = load_dataset()

    validate_columns(df)

    generate_distribution_report(df)

    print("\nCATEGORICAL EDA COMPLETED SUCCESSFULLY.")


if __name__ == "__main__":
    main()
