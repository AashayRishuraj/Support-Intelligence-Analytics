
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


# ============================================================
# PROJECT: Customer Support Intelligence & Operations
# FILE: eda_bivariate_analysis.py
# PURPOSE: Categorical vs Numerical Analysis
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


# Each analysis defines a categorical grouping and
# a numerical metric.

ANALYSES = [
    {
        "category": "category",
        "metric": "resolution_time_hours",
        "title": "Average Resolution Time by Ticket Category",
        "filename": "resolution_time_by_category.png",
    },
    {
        "category": "priority",
        "metric": "customer_satisfaction_score",
        "title": "Customer Satisfaction by Priority",
        "filename": "satisfaction_by_priority.png",
    },
    {
        "category": "escalated_to_human",
        "metric": "resolution_time_hours",
        "title": "Resolution Time by Escalation Status",
        "filename": "resolution_time_by_escalation.png",
    },
    {
        "category": "channel",
        "metric": "first_response_time_hours",
        "title": "First Response Time by Support Channel",
        "filename": "response_time_by_channel.png",
    },
    {
        "category": "assigned_team",
        "metric": "issue_complexity_score",
        "title": "Average Issue Complexity by Assigned Team",
        "filename": "complexity_by_team.png",
    },
    {
        "category": "customer_segment",
        "metric": "reopen_count",
        "title": "Average Reopen Count by Customer Segment",
        "filename": "reopen_count_by_segment.png",
    },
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
    """Validate all required analysis columns."""

    required_columns = set()

    for analysis in ANALYSES:
        required_columns.add(analysis["category"])
        required_columns.add(analysis["metric"])

    missing = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )


def prepare_analysis_data(
    df,
    category,
    metric
):
    """
    Prepare data for one bivariate analysis.

    Negative resolution times are excluded.
    Missing category and metric values are excluded
    from that particular grouped analysis.
    """

    data = df[
        [category, metric]
    ].copy()

    if metric == "resolution_time_hours":
        data.loc[
            data[metric] < 0,
            metric
        ] = float("nan")

    data = data.dropna(
        subset=[category, metric]
    )

    return data


def calculate_group_statistics(
    data,
    category,
    metric
):
    """Calculate grouped descriptive statistics."""

    summary = (
        data.groupby(category)[metric]
        .agg(
            ticket_count="count",
            mean="mean",
            median="median",
            minimum="min",
            maximum="max",
            standard_deviation="std"
        )
        .reset_index()
        .sort_values(
            by="mean",
            ascending=False
        )
    )

    return summary


def create_bar_chart(
    summary,
    category,
    metric,
    title,
    filename
):
    """Create a horizontal bar chart."""

    if summary.empty:
        print(
            f"Skipping chart: no valid data for {title}"
        )
        return

    fig, ax = plt.subplots(
        figsize=(11, 6)
    )

    ax.barh(
        summary[category].astype(str),
        summary["mean"],
        edgecolor="black",
        alpha=0.8
    )

    ax.set_title(
        title,
        fontsize=14,
        fontweight="bold"
    )

    ax.set_xlabel(
        f"Average {metric.replace('_', ' ').title()}"
    )

    ax.set_ylabel(
        category.replace("_", " ").title()
    )

    ax.invert_yaxis()

    ax.grid(
        axis="x",
        linestyle="--",
        alpha=0.3
    )

    for index, value in enumerate(
        summary["mean"]
    ):
        ax.text(
            value,
            index,
            f" {value:.2f}",
            va="center",
            fontsize=9
        )

    plt.tight_layout()

    output_path = FIGURE_DIR / filename

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)

    print(f"Saved chart: {output_path}")


def generate_bivariate_report(df):
    """Generate grouped numerical analysis and charts."""

    report = []

    report.append("=" * 90)
    report.append(
        "BIVARIATE ANALYSIS: CATEGORICAL VS NUMERICAL VARIABLES"
    )
    report.append("=" * 90)

    for analysis in ANALYSES:

        category = analysis["category"]
        metric = analysis["metric"]

        print(
            f"\nAnalysing {metric} by {category}..."
        )

        data = prepare_analysis_data(
            df,
            category,
            metric
        )

        summary = calculate_group_statistics(
            data,
            category,
            metric
        )

        report.append(
            f"\n\n{analysis['title'].upper()}"
        )

        report.append("-" * 90)

        report.append(
            f"Grouping variable: {category}"
        )

        report.append(
            f"Numerical variable: {metric}"
        )

        report.append(
            f"Valid observations: {len(data):,}"
        )

        report.append(
            f"Missing or excluded observations: "
            f"{len(df) - len(data):,}"
        )

        report.append("")

        if summary.empty:
            report.append(
                "No valid observations available."
            )
            continue

        report.append(
            summary.to_string(
                index=False,
                float_format=lambda value: f"{value:.3f}"
            )
        )

        report.append("")

        create_bar_chart(
            summary=summary,
            category=category,
            metric=metric,
            title=analysis["title"],
            filename=analysis["filename"]
        )

    report.append("\n" + "=" * 90)
    report.append("END OF BIVARIATE ANALYSIS")
    report.append("=" * 90)

    report_path = (
        REPORT_DIR
        / "eda_bivariate_analysis.txt"
    )

    report_path.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

    print(
        f"\nReport saved: {report_path}"
    )


def main():

    print("=" * 60)
    print("BIVARIATE ANALYSIS STARTED")
    print("=" * 60)

    df = load_dataset()

    validate_columns(df)

    generate_bivariate_report(df)

    print(
        "\nBIVARIATE ANALYSIS COMPLETED SUCCESSFULLY."
    )


if __name__ == "__main__":
    main()
