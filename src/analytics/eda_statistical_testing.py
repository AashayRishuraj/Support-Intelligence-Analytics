
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import kruskal, mannwhitneyu


# ============================================================
# PROJECT: Customer Support Intelligence & Operations
# FILE: eda_statistical_testing.py
# PURPOSE: Statistical Hypothesis Testing
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "support_tickets_cleaned.parquet"
)

REPORT_DIR = PROJECT_ROOT / "reports" / "analysis"
FIGURE_DIR = PROJECT_ROOT / "reports" / "figures"

REPORT_DIR.mkdir(parents=True, exist_ok=True)
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

ALPHA = 0.05


def load_dataset():
    """Load cleaned dataset."""

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    print("Loading cleaned dataset...")

    df = pd.read_parquet(DATA_PATH)

    print(f"Loaded {len(df):,} records.")

    return df


def validate_columns(df):
    """Validate required columns."""

    required = [
        "category",
        "priority",
        "escalated_to_human",
        "channel",
        "assigned_team",
        "customer_segment",
        "resolution_time_hours",
        "customer_satisfaction_score",
        "first_response_time_hours",
        "issue_complexity_score",
        "reopen_count",
    ]

    missing = [
        column
        for column in required
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )


def clean_metric_data(
    df,
    group_column,
    metric_column
):
    """Prepare data for one statistical test."""

    data = df[
        [group_column, metric_column]
    ].copy()

    data = data.dropna(
        subset=[group_column, metric_column]
    )

    if metric_column == "resolution_time_hours":
        data = data[
            data[metric_column] >= 0
        ]

    return data


def calculate_epsilon_squared(
    statistic,
    group_count,
    observation_count
):
    """
    Calculate Kruskal-Wallis epsilon-squared effect size.

    This is an approximate rank-based effect size.
    """

    if observation_count <= group_count:
        return float("nan")

    value = (
        statistic - group_count + 1
    ) / (
        observation_count - group_count
    )

    return max(0.0, value)


def calculate_rank_biserial(
    u_statistic,
    first_group_count,
    second_group_count
):
    """Calculate rank-biserial effect size for Mann-Whitney."""

    denominator = (
        first_group_count * second_group_count
    )

    if denominator == 0:
        return float("nan")

    return (
        2 * u_statistic / denominator
    ) - 1


def holm_adjust(p_values):
    """
    Calculate Holm-adjusted p-values.

    Controls family-wise error rate across the
    six statistical tests.
    """

    total = len(p_values)

    ordered = sorted(
        range(total),
        key=lambda index: p_values[index]
    )

    adjusted = [0.0] * total

    running_max = 0.0

    for rank, index in enumerate(ordered):

        multiplier = total - rank

        value = min(
            1.0,
            p_values[index] * multiplier
        )

        running_max = max(
            running_max,
            value
        )

        adjusted[index] = running_max

    return adjusted


def run_kruskal_test(
    df,
    group_column,
    metric_column,
    test_name,
    report
):
    """Run a Kruskal-Wallis test."""

    data = clean_metric_data(
        df,
        group_column,
        metric_column
    )

    groups = []

    group_summaries = []

    for group_name, group_data in data.groupby(
        group_column
    ):

        values = group_data[
            metric_column
        ].to_numpy()

        if len(values) > 0:
            groups.append(values)

            group_summaries.append(
                {
                    "group": str(group_name),
                    "count": len(values),
                    "median": float(
                        group_data[metric_column].median()
                    ),
                    "mean": float(
                        group_data[metric_column].mean()
                    ),
                }
            )

    if len(groups) < 2:
        raise ValueError(
            f"Insufficient groups for {test_name}"
        )

    result = kruskal(*groups)

    observation_count = sum(
        len(group)
        for group in groups
    )

    effect_size = calculate_epsilon_squared(
        statistic=result.statistic,
        group_count=len(groups),
        observation_count=observation_count
    )

    report.append(f"\n{test_name}")
    report.append("-" * 80)

    report.append(
        f"Grouping variable: {group_column}"
    )

    report.append(
        f"Numerical variable: {metric_column}"
    )

    report.append(
        f"Observations included: {observation_count:,}"
    )

    report.append(
        f"Number of groups: {len(groups)}"
    )

    report.append(
        f"Kruskal-Wallis H statistic: "
        f"{result.statistic:.6f}"
    )

    report.append(
        f"Raw p-value: {result.pvalue:.6e}"
    )

    report.append(
        f"Approximate epsilon-squared: "
        f"{effect_size:.6f}"
    )

    report.append(
        "\nGroup-level descriptive statistics:"
    )

    for summary in group_summaries:

        report.append(
            f"{summary['group']}: "
            f"Count={summary['count']:,}, "
            f"Mean={summary['mean']:.4f}, "
            f"Median={summary['median']:.4f}"
        )

    return {
        "name": test_name,
        "statistic": float(result.statistic),
        "p_value": float(result.pvalue),
        "effect_size": float(effect_size),
        "observations": observation_count,
        "groups": len(groups),
        "test_type": "Kruskal-Wallis",
    }


def run_mannwhitney_test(
    df,
    group_column,
    metric_column,
    test_name,
    report
):
    """Compare escalation Yes and No using Mann-Whitney U."""

    data = clean_metric_data(
        df,
        group_column,
        metric_column
    )

    first_group = data.loc[
        data[group_column] == "Yes",
        metric_column
    ].to_numpy()

    second_group = data.loc[
        data[group_column] == "No",
        metric_column
    ].to_numpy()

    if len(first_group) == 0 or len(second_group) == 0:
        raise ValueError(
            f"Insufficient observations for {test_name}"
        )

    result = mannwhitneyu(
        first_group,
        second_group,
        alternative="two-sided",
        method="asymptotic"
    )

    effect_size = calculate_rank_biserial(
        u_statistic=result.statistic,
        first_group_count=len(first_group),
        second_group_count=len(second_group)
    )

    report.append(f"\n{test_name}")
    report.append("-" * 80)

    report.append(
        "Comparison: Escalated Yes vs Escalated No"
    )

    report.append(
        f"First group observations: {len(first_group):,}"
    )

    report.append(
        f"Second group observations: {len(second_group):,}"
    )

    report.append(
        f"Yes group median: "
        f"{pd.Series(first_group).median():.4f}"
    )

    report.append(
        f"No group median: "
        f"{pd.Series(second_group).median():.4f}"
    )

    report.append(
        f"Mann-Whitney U statistic: "
        f"{result.statistic:.4f}"
    )

    report.append(
        f"Raw p-value: {result.pvalue:.6e}"
    )

    report.append(
        f"Rank-biserial effect size: "
        f"{effect_size:.6f}"
    )

    return {
        "name": test_name,
        "statistic": float(result.statistic),
        "p_value": float(result.pvalue),
        "effect_size": float(effect_size),
        "observations": len(first_group) + len(second_group),
        "groups": 2,
        "test_type": "Mann-Whitney U",
    }


def create_results_chart(results):
    """Create a chart of Holm-adjusted p-values."""

    names = [
        result["name"]
        for result in results
    ]

    adjusted_values = [
        result["adjusted_p_value"]
        for result in results
    ]

    # Plot -log10 adjusted p-values so very small
    # p-values can be displayed more clearly.

    plotted_values = [
        -__import__("math").log10(
            max(value, 1e-300)
        )
        for value in adjusted_values
    ]

    fig, ax = plt.subplots(
        figsize=(11, 6)
    )

    ax.barh(
        names,
        plotted_values,
        edgecolor="black",
        alpha=0.8
    )

    significance_threshold = (
        -__import__("math").log10(ALPHA)
    )

    ax.axvline(
        significance_threshold,
        linestyle="--",
        label="Adjusted significance threshold (0.05)"
    )

    ax.set_title(
        "Statistical Test Results: Holm-Adjusted P-values",
        fontsize=14,
        fontweight="bold"
    )

    ax.set_xlabel(
        "-log10(Holm-adjusted p-value)"
    )

    ax.set_ylabel(
        "Hypothesis Test"
    )

    ax.legend()

    ax.grid(
        axis="x",
        linestyle="--",
        alpha=0.3
    )

    plt.tight_layout()

    output_path = (
        FIGURE_DIR
        / "statistical_hypothesis_test_results.png"
    )

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)

    print(f"Saved chart: {output_path}")


def main():

    print("=" * 60)
    print("STATISTICAL HYPOTHESIS TESTING STARTED")
    print("=" * 60)

    df = load_dataset()

    validate_columns(df)

    report = []

    report.append("=" * 90)
    report.append(
        "STATISTICAL HYPOTHESIS TESTING REPORT"
    )
    report.append("=" * 90)

    report.append(
        "\nSIGNIFICANCE LEVEL: 0.05"
    )

    report.append(
        "Multiple-testing correction: Holm method"
    )

    results = []

    # --------------------------------------------------------
    # TEST 1: Resolution time across categories
    # --------------------------------------------------------

    print("\nTest 1: Resolution time across categories")

    results.append(
        run_kruskal_test(
            df,
            "category",
            "resolution_time_hours",
            "TEST 1: RESOLUTION TIME BY CATEGORY",
            report
        )
    )

    # --------------------------------------------------------
    # TEST 2: Satisfaction across priorities
    # --------------------------------------------------------

    print("\nTest 2: Satisfaction across priorities")

    results.append(
        run_kruskal_test(
            df,
            "priority",
            "customer_satisfaction_score",
            "TEST 2: SATISFACTION BY PRIORITY",
            report
        )
    )

    # --------------------------------------------------------
    # TEST 3: Escalated vs non-escalated resolution time
    # --------------------------------------------------------

    print("\nTest 3: Escalation vs resolution time")

    results.append(
        run_mannwhitney_test(
            df,
            "escalated_to_human",
            "resolution_time_hours",
            "TEST 3: RESOLUTION TIME BY ESCALATION",
            report
        )
    )

    # --------------------------------------------------------
    # TEST 4: Response time across channels
    # --------------------------------------------------------

    print("\nTest 4: Response time across channels")

    results.append(
        run_kruskal_test(
            df,
            "channel",
            "first_response_time_hours",
            "TEST 4: RESPONSE TIME BY CHANNEL",
            report
        )
    )

    # --------------------------------------------------------
    # TEST 5: Complexity across assigned teams
    # --------------------------------------------------------

    print("\nTest 5: Complexity across assigned teams")

    results.append(
        run_kruskal_test(
            df,
            "assigned_team",
            "issue_complexity_score",
            "TEST 5: COMPLEXITY BY ASSIGNED TEAM",
            report
        )
    )

    # --------------------------------------------------------
    # TEST 6: Reopen count across customer segments
    # --------------------------------------------------------

    print("\nTest 6: Reopen count across customer segments")

    results.append(
        run_kruskal_test(
            df,
            "customer_segment",
            "reopen_count",
            "TEST 6: REOPEN COUNT BY CUSTOMER SEGMENT",
            report
        )
    )

    # --------------------------------------------------------
    # Apply Holm correction
    # --------------------------------------------------------

    adjusted = holm_adjust(
        [
            result["p_value"]
            for result in results
        ]
    )

    report.append(
        "\n\nMULTIPLE TESTING CORRECTION"
    )

    report.append("-" * 90)

    for result, adjusted_p in zip(
        results,
        adjusted
    ):

        result["adjusted_p_value"] = adjusted_p

        result["significant"] = (
            adjusted_p < ALPHA
        )

        report.append(
            f"\n{result['name']}"
        )

        report.append(
            f"Test type: {result['test_type']}"
        )

        report.append(
            f"Raw p-value: {result['p_value']:.6e}"
        )

        report.append(
            f"Holm-adjusted p-value: "
            f"{adjusted_p:.6e}"
        )

        report.append(
            f"Effect size: {result['effect_size']:.6f}"
        )

        report.append(
            "Statistically significant after correction: "
            + (
                "Yes"
                if result["significant"]
                else "No"
            )
        )

    report.append(
        "\n\nINTERPRETATION AND LIMITATIONS"
    )

    report.append("-" * 90)

    report.append(
        "1. Statistical significance does not establish causation."
    )

    report.append(
        "2. Kruskal-Wallis identifies distributional differences "
        "but does not identify which specific groups differ."
    )

    report.append(
        "3. Post-hoc testing is required to identify specific "
        "group pairs after a significant Kruskal-Wallis result."
    )

    report.append(
        "4. Effect sizes should be considered alongside p-values."
    )

    report.append(
        "5. Large sample sizes can make small differences "
        "statistically significant."
    )

    report.append(
        "6. Missing values were excluded from the relevant tests."
    )

    report.append(
        "7. Negative resolution times were excluded."
    )

    report.append(
        "8. The dataset is synthetic."
    )

    report.append(
        "9. The tests assume independent observations; repeated "
        "tickets from the same customers may violate this assumption."
    )

    report.append(
        "10. Results should be treated as exploratory evidence, "
        "not causal proof."
    )

    report.append("\n" + "=" * 90)

    report.append(
        "END OF STATISTICAL HYPOTHESIS TESTING"
    )

    report.append("=" * 90)

    report_path = (
        REPORT_DIR
        / "eda_statistical_testing.txt"
    )

    report_path.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

    create_results_chart(results)

    print(
        f"\nReport saved: {report_path}"
    )

    print(
        "\nSTATISTICAL HYPOTHESIS TESTING COMPLETED."
    )


if __name__ == "__main__":
    main()
