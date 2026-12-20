
from pathlib import Path
from itertools import combinations

import numpy as np
import pandas as pd
from scipy.stats import norm, rankdata


PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "support_tickets_cleaned.parquet"
)

REPORT_PATH = (
    PROJECT_ROOT
    / "reports"
    / "analysis"
    / "eda_posthoc_analysis.txt"
)


def holm_correction(p_values):
    """Apply Holm's step-down multiple-testing correction."""

    p_values = np.asarray(p_values, dtype=float)
    total = len(p_values)

    if total == 0:
        return np.array([], dtype=float)

    sorted_indices = np.argsort(p_values)
    sorted_p = p_values[sorted_indices]

    adjusted_sorted = np.maximum.accumulate(
        (total - np.arange(total)) * sorted_p
    )

    adjusted_sorted = np.minimum(adjusted_sorted, 1.0)

    adjusted = np.empty(total)
    adjusted[sorted_indices] = adjusted_sorted

    return adjusted


def dunn_test(data, group_column, value_column):
    """
    Perform Dunn's pairwise post-hoc test using pooled ranks,
    tie correction and Holm-adjusted p-values.
    """

    subset = data[[group_column, value_column]].dropna().copy()

    subset[value_column] = pd.to_numeric(
        subset[value_column],
        errors="coerce"
    )

    subset = subset.dropna()

    groups = sorted(subset[group_column].unique())

    if len(groups) < 2:
        raise ValueError(
            f"At least two groups are required for {group_column}."
        )

    values = subset[value_column].to_numpy(dtype=float)

    if not np.isfinite(values).all():
        raise ValueError(
            f"Non-finite values found in {value_column}."
        )

    # Calculate pooled ranks across all groups.
    ranks = rankdata(values, method="average")

    subset["rank"] = ranks

    total_n = len(subset)

    # Tie correction for tied observations.
    _, tie_counts = np.unique(values, return_counts=True)

    tie_sum = np.sum(tie_counts**3 - tie_counts)

    tie_correction = 1 - (
        tie_sum / (total_n**3 - total_n)
    )

    if tie_correction <= 0:
        raise ValueError("Invalid tie correction value.")

    # Calculate group-level rank statistics.
    group_stats = (
        subset.groupby(group_column)
        .agg(
            count=(value_column, "size"),
            mean_value=(value_column, "mean"),
            median_value=(value_column, "median"),
            mean_rank=("rank", "mean")
        )
        .reset_index()
    )

    group_info = group_stats.set_index(group_column).to_dict(
        orient="index"
    )

    comparisons = []

    variance_constant = (
        total_n * (total_n + 1) / 12
    ) * tie_correction

    # Perform pairwise Dunn comparisons.
    for group_a, group_b in combinations(groups, 2):

        n_a = group_info[group_a]["count"]
        n_b = group_info[group_b]["count"]

        rank_a = group_info[group_a]["mean_rank"]
        rank_b = group_info[group_b]["mean_rank"]

        standard_error = np.sqrt(
            variance_constant * (
                (1 / n_a) + (1 / n_b)
            )
        )

        z_statistic = (rank_a - rank_b) / standard_error

        p_value = 2 * norm.sf(abs(z_statistic))

        comparisons.append({
            "Group A": group_a,
            "Group B": group_b,
            "N A": n_a,
            "N B": n_b,
            "Mean A": group_info[group_a]["mean_value"],
            "Mean B": group_info[group_b]["mean_value"],
            "Median A": group_info[group_a]["median_value"],
            "Median B": group_info[group_b]["median_value"],
            "Mean Rank A": rank_a,
            "Mean Rank B": rank_b,
            "Z Statistic": z_statistic,
            "Raw P Value": p_value
        })

    comparison_df = pd.DataFrame(comparisons)

    comparison_df["Holm Adjusted P Value"] = holm_correction(
        comparison_df["Raw P Value"].to_numpy()
    )

    comparison_df["Significant"] = (
        comparison_df["Holm Adjusted P Value"] < 0.05
    )

    comparison_df = comparison_df.sort_values(
        "Holm Adjusted P Value"
    ).reset_index(drop=True)

    return group_stats, comparison_df


def format_results(title, group_stats, comparisons):

    lines = []

    lines.append("=" * 90)
    lines.append(title)
    lines.append("=" * 90)

    lines.append("\nGROUP-LEVEL STATISTICS")
    lines.append("-" * 90)

    lines.append(
        group_stats.to_string(
            index=False,
            float_format=lambda x: f"{x:.5f}"
        )
    )

    lines.append("\nPAIRWISE DUNN TEST RESULTS")
    lines.append("-" * 90)

    lines.append(
        comparisons.to_string(
            index=False,
            float_format=lambda x: f"{x:.8g}"
        )
    )

    significant = comparisons[
        comparisons["Significant"]
    ]

    lines.append("\nSIGNIFICANT PAIRWISE DIFFERENCES")
    lines.append("-" * 90)

    if significant.empty:
        lines.append(
            "No significant pairwise differences after Holm correction."
        )
    else:
        for _, row in significant.iterrows():

            if row["Mean Rank A"] > row["Mean Rank B"]:
                direction = (
                    f"{row['Group A']} has a higher mean rank "
                    f"than {row['Group B']}"
                )
            else:
                direction = (
                    f"{row['Group B']} has a higher mean rank "
                    f"than {row['Group A']}"
                )

            lines.append(
                f"{row['Group A']} vs {row['Group B']}: "
                f"{direction}; "
                f"adjusted p-value = "
                f"{row['Holm Adjusted P Value']:.8g}"
            )

    lines.append("\n")

    return "\n".join(lines)


def main():

    print("Loading cleaned dataset...")

    df = pd.read_parquet(DATA_PATH)

    print(f"Loaded {len(df):,} records.")

    report_sections = []

    # -------------------------------------------------
    # TEST 1: Resolution time by category
    # -------------------------------------------------

    print("\nRunning Dunn test: Resolution time by category...")

    resolution_data = df[
        df["resolution_time_hours"].notna()
        & (df["resolution_time_hours"] >= 0)
    ].copy()

    stats_1, results_1 = dunn_test(
        resolution_data,
        "category",
        "resolution_time_hours"
    )

    report_sections.append(
        format_results(
            "POST-HOC TEST 1: RESOLUTION TIME BY CATEGORY",
            stats_1,
            results_1
        )
    )

    print(
        f"Completed {len(results_1)} pairwise comparisons."
    )

    # -------------------------------------------------
    # TEST 2: Satisfaction by priority
    # -------------------------------------------------

    print("\nRunning Dunn test: Satisfaction by priority...")

    satisfaction_data = df[
        df["customer_satisfaction_score"].notna()
    ].copy()

    stats_2, results_2 = dunn_test(
        satisfaction_data,
        "priority",
        "customer_satisfaction_score"
    )

    report_sections.append(
        format_results(
            "POST-HOC TEST 2: SATISFACTION BY PRIORITY",
            stats_2,
            results_2
        )
    )

    print(
        f"Completed {len(results_2)} pairwise comparisons."
    )

    # -------------------------------------------------
    # TEST 3: Complexity by assigned team
    # -------------------------------------------------

    print("\nRunning Dunn test: Complexity by assigned team...")

    complexity_data = df[
        df["issue_complexity_score"].notna()
    ].copy()

    stats_3, results_3 = dunn_test(
        complexity_data,
        "assigned_team",
        "issue_complexity_score"
    )

    report_sections.append(
        format_results(
            "POST-HOC TEST 3: COMPLEXITY BY ASSIGNED TEAM",
            stats_3,
            results_3
        )
    )

    print(
        f"Completed {len(results_3)} pairwise comparisons."
    )

    # -------------------------------------------------
    # SAVE REPORT
    # -------------------------------------------------

    REPORT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(REPORT_PATH, "w", encoding="utf-8") as file:

        file.write(
            "POST-HOC PAIRWISE ANALYSIS REPORT\n"
            "Method: Dunn's test with Holm correction\n"
            "Significance level: 0.05\n\n"
        )

        file.write("\n".join(report_sections))

        file.write(
            "\n\nINTERPRETATION AND LIMITATIONS\n"
            "------------------------------------------\n"
            "1. Dunn's test identifies pairwise distributional "
            "differences.\n"
            "2. Holm correction is applied separately within "
            "each test family.\n"
            "3. Statistical significance does not establish "
            "causation.\n"
            "4. Mean ranks describe relative positions in the "
            "pooled data.\n"
            "5. Missing values were excluded.\n"
            "6. Negative resolution times were excluded.\n"
            "7. The dataset is synthetic.\n"
            "8. Repeated tickets from the same customers may "
            "violate independence.\n"
            "9. Results should be treated as exploratory evidence.\n"
        )

    print("\n" + "=" * 65)
    print("POST-HOC ANALYSIS COMPLETED SUCCESSFULLY")
    print("=" * 65)

    print(f"Report saved: {REPORT_PATH}")


if __name__ == "__main__":
    main()
