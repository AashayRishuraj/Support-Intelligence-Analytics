
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


# ============================================================
# PROJECT: Customer Support Intelligence & Operations
# FILE: eda_numerical_analysis.py
# PURPOSE: Numerical Distribution and Outlier Analysis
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

NUMERICAL_COLUMNS = [
    "first_response_time_hours",
    "resolution_time_hours",
    "resolution_wallclock_hours",
    "paused_hours",
    "customer_satisfaction_score",
    "customer_age",
    "customer_tenure_months",
    "issue_complexity_score",
    "reopen_count",
]


def load_dataset():
    """Load the cleaned dataset."""

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    print("Loading cleaned dataset...")

    df = pd.read_parquet(DATA_PATH)

    print(f"Loaded {len(df):,} records.")

    return df


def validate_columns(df):
    """Validate required numerical columns."""

    missing = [
        column
        for column in NUMERICAL_COLUMNS
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing numerical columns: {missing}"
        )


def get_analysis_data(df, column):
    """
    Return non-missing values for analysis.

    Negative resolution times are excluded from the
    distribution plots and statistics but counted separately.

    Original data is never modified.
    """

    values = df[column].dropna()

    negative_count = 0

    if column == "resolution_time_hours":
        negative_count = int((values < 0).sum())
        values = values[values >= 0]

    return values, negative_count


def create_histogram(values, column):
    """Create a histogram with a readable display range."""

    if values.empty:
        print(
            f"Skipping histogram for {column}: no valid data."
        )
        return

    display_limit = values.quantile(0.99)

    if pd.isna(display_limit) or display_limit <= 0:
        display_values = values
        excluded_count = 0
    else:
        display_values = values[values <= display_limit]
        excluded_count = int(
            (values > display_limit).sum()
        )

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.hist(
        display_values,
        bins=40,
        edgecolor="black",
        alpha=0.8
    )

    ax.set_title(
        f"Distribution of {column.replace('_', ' ').title()}",
        fontsize=14,
        fontweight="bold"
    )

    ax.set_xlabel(
        column.replace("_", " ").title()
    )

    ax.set_ylabel("Number of Records")

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.3
    )

    ax.text(
        0.98,
        0.95,
        (
            "Values above 99th percentile excluded "
            f"from display: {excluded_count:,}"
        ),
        transform=ax.transAxes,
        ha="right",
        va="top",
        fontsize=8
    )

    plt.tight_layout()

    output_path = (
        FIGURE_DIR / f"{column}_histogram.png"
    )

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)

    print(f"Saved histogram: {output_path}")


def create_boxplot(values, column):
    """Create a box plot using a 99th percentile display cap."""

    if values.empty:
        print(
            f"Skipping box plot for {column}: no valid data."
        )
        return

    display_limit = values.quantile(0.99)

    if pd.isna(display_limit) or display_limit <= 0:
        display_values = values
    else:
        display_values = values.clip(
            upper=display_limit
        )

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.boxplot(
        display_values,
        orientation="horizontal",
        patch_artist=True,
        showmeans=True
    )

    ax.set_title(
        f"Box Plot of {column.replace('_', ' ').title()}",
        fontsize=14,
        fontweight="bold"
    )

    ax.set_xlabel(
        column.replace("_", " ").title()
    )

    ax.grid(
        axis="x",
        linestyle="--",
        alpha=0.3
    )

    plt.tight_layout()

    output_path = (
        FIGURE_DIR / f"{column}_boxplot.png"
    )

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)

    print(f"Saved box plot: {output_path}")


def generate_numerical_report(df):
    """Generate numerical statistics and outlier summaries."""

    report = []

    report.append("=" * 80)
    report.append(
        "NUMERICAL DISTRIBUTION AND OUTLIER ANALYSIS"
    )
    report.append("=" * 80)

    for column in NUMERICAL_COLUMNS:

        values, negative_count = get_analysis_data(
            df,
            column
        )

        report.append(
            f"\nVARIABLE: {column.upper()}"
        )

        report.append("-" * 80)

        if values.empty:
            report.append(
                "No valid observations available."
            )
            continue

        q1 = values.quantile(0.25)
        q3 = values.quantile(0.75)

        iqr = q3 - q1

        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr

        iqr_outliers = (
            (values < lower_bound)
            | (values > upper_bound)
        ).sum()

        report.append(
            f"Valid observations: {len(values):,}"
        )

        report.append(
            f"Missing observations: "
            f"{df[column].isna().sum():,}"
        )

        if negative_count:
            report.append(
                "Negative resolution values excluded: "
                f"{negative_count:,}"
            )

        report.append(
            f"Mean: {values.mean():.4f}"
        )

        report.append(
            f"Median: {values.median():.4f}"
        )

        report.append(
            f"Standard deviation: {values.std():.4f}"
        )

        report.append(
            f"Minimum: {values.min():.4f}"
        )

        report.append(
            f"Maximum: {values.max():.4f}"
        )

        report.append(
            f"25th percentile: {q1:.4f}"
        )

        report.append(
            f"75th percentile: {q3:.4f}"
        )

        report.append(
            f"IQR: {iqr:.4f}"
        )

        report.append(
            f"IQR outlier count: {iqr_outliers:,}"
        )

        create_histogram(values, column)

        create_boxplot(values, column)

    report.append("\n" + "=" * 80)
    report.append("END OF NUMERICAL ANALYSIS")
    report.append("=" * 80)

    report_path = (
        REPORT_DIR
        / "eda_numerical_distribution.txt"
    )

    report_path.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

    print(f"\nReport saved: {report_path}")


def main():

    print("=" * 60)
    print("NUMERICAL EDA STARTED")
    print("=" * 60)

    df = load_dataset()

    validate_columns(df)

    generate_numerical_report(df)

    print(
        "\nNUMERICAL EDA COMPLETED SUCCESSFULLY."
    )


if __name__ == "__main__":
    main()
