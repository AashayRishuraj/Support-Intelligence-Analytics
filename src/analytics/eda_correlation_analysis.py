
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


# ============================================================
# PROJECT: Customer Support Intelligence & Operations
# FILE: eda_correlation_analysis.py
# PURPOSE: Pearson and Spearman Correlation Analysis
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


CORRELATION_COLUMNS = [
    "first_response_time_hours",
    "resolution_time_hours",
    "resolution_wallclock_hours",
    "paused_hours",
    "customer_satisfaction_score",
    "customer_age",
    "customer_tenure_months",
    "previous_tickets",
    "issue_complexity_score",
    "reopen_count",
    "sla_target_hours",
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
    """Validate the required columns."""

    missing = [
        column
        for column in CORRELATION_COLUMNS
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing columns: {missing}"
        )


def prepare_data(df):
    """
    Prepare numerical variables for correlation.

    Negative resolution times are excluded because they
    represent invalid duration observations.

    Missing values are handled pairwise by pandas
    correlation calculations.
    """

    correlation_df = df[
        CORRELATION_COLUMNS
    ].copy()

    correlation_df.loc[
        correlation_df["resolution_time_hours"] < 0,
        "resolution_time_hours"
    ] = float("nan")

    return correlation_df


def create_heatmap(
    correlation_matrix,
    method
):
    """Create a correlation heatmap."""

    fig, ax = plt.subplots(
        figsize=(13, 10)
    )

    image = ax.imshow(
        correlation_matrix,
        aspect="auto",
        vmin=-1,
        vmax=1
    )

    ax.set_title(
        f"{method} Correlation Matrix",
        fontsize=15,
        fontweight="bold"
    )

    labels = [
        column.replace("_", " ").title()
        for column in correlation_matrix.columns
    ]

    ax.set_xticks(
        range(len(labels))
    )

    ax.set_yticks(
        range(len(labels))
    )

    ax.set_xticklabels(
        labels,
        rotation=60,
        ha="right",
        fontsize=8
    )

    ax.set_yticklabels(
        labels,
        fontsize=8
    )

    for row in range(
        len(correlation_matrix)
    ):
        for col in range(
            len(correlation_matrix)
        ):

            value = correlation_matrix.iloc[
                row,
                col
            ]

            if pd.notna(value):
                ax.text(
                    col,
                    row,
                    f"{value:.2f}",
                    ha="center",
                    va="center",
                    fontsize=7
                )

    fig.colorbar(
        image,
        ax=ax,
        label="Correlation Coefficient"
    )

    plt.tight_layout()

    output_path = (
        FIGURE_DIR
        / f"{method.lower()}_correlation_heatmap.png"
    )

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)

    print(f"Saved heatmap: {output_path}")


def extract_strong_relationships(
    correlation_matrix,
    method
):
    """Extract unique variable pairs with notable correlations."""

    relationships = []

    columns = correlation_matrix.columns

    for i in range(len(columns)):
        for j in range(i + 1, len(columns)):

            value = correlation_matrix.iloc[i, j]

            if pd.isna(value):
                continue

            relationships.append(
                (
                    columns[i],
                    columns[j],
                    value
                )
            )

    relationships.sort(
        key=lambda item: abs(item[2]),
        reverse=True
    )

    report = []

    report.append(
        f"\n{method.upper()} CORRELATION RELATIONSHIPS"
    )

    report.append("-" * 80)

    for col1, col2, value in relationships:

        if abs(value) >= 0.30:
            strength = "Moderate or stronger"
        elif abs(value) >= 0.10:
            strength = "Weak"
        else:
            strength = "Very weak"

        direction = (
            "Positive"
            if value > 0
            else "Negative"
        )

        report.append(
            f"{col1} vs {col2}"
        )

        report.append(
            f"Correlation: {value:.4f}"
        )

        report.append(
            f"Strength: {strength}"
        )

        report.append(
            f"Direction: {direction}"
        )

        report.append("")

    return report


def main():

    print("=" * 60)
    print("CORRELATION ANALYSIS STARTED")
    print("=" * 60)

    df = load_dataset()

    validate_columns(df)

    correlation_df = prepare_data(df)

    print("\nCalculating Pearson correlations...")

    pearson_matrix = correlation_df.corr(
        method="pearson"
    )

    print("Calculating Spearman correlations...")

    spearman_matrix = correlation_df.corr(
        method="spearman"
    )

    create_heatmap(
        pearson_matrix,
        "Pearson"
    )

    create_heatmap(
        spearman_matrix,
        "Spearman"
    )

    report = []

    report.append("=" * 80)
    report.append(
        "CUSTOMER SUPPORT CORRELATION ANALYSIS"
    )
    report.append("=" * 80)

    report.append(
        "\nPEARSON CORRELATION MATRIX"
    )

    report.append(
        pearson_matrix.to_string(
            float_format=lambda value: f"{value:.3f}"
        )
    )

    report.append(
        "\nSPEARMAN CORRELATION MATRIX"
    )

    report.append(
        spearman_matrix.to_string(
            float_format=lambda value: f"{value:.3f}"
        )
    )

    report.extend(
        extract_strong_relationships(
            pearson_matrix,
            "Pearson"
        )
    )

    report.extend(
        extract_strong_relationships(
            spearman_matrix,
            "Spearman"
        )
    )

    report.append("\n" + "=" * 80)

    report.append(
        "INTERPRETATION NOTES"
    )

    report.append("=" * 80)

    report.append(
        "1. Correlation measures association, not causation."
    )

    report.append(
        "2. Pearson measures linear relationships."
    )

    report.append(
        "3. Spearman measures monotonic relationships."
    )

    report.append(
        "4. Negative resolution times were excluded."
    )

    report.append(
        "5. Missing values are handled pairwise."
    )

    report.append(
        "6. Correlation does not establish business impact."
    )

    report_path = (
        REPORT_DIR
        / "eda_correlation_analysis.txt"
    )

    report_path.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

    print(
        f"\nReport saved: {report_path}"
    )

    print(
        "\nCORRELATION ANALYSIS COMPLETED SUCCESSFULLY."
    )


if __name__ == "__main__":
    main()
