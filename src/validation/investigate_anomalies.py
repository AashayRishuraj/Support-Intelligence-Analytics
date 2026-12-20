
from pathlib import Path

import pandas as pd


DATA_PATH = Path("data/raw/with_ai_train.parquet")
REPORT_DIR = Path("reports/data_quality")
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Load only the columns needed for this investigation.
columns = [
    "ticket_id",
    "created_at",
    "first_resolved_at",
    "resolved_at",
    "closed_at",
    "status",
    "auto_resolved",
    "escalated_to_human",
    "escalation_reason",
    "resolution_time_hours",
    "resolution_wallclock_hours",
    "paused_hours",
    "sla_target_hours",
    "sla_breached",
    "sla_breach_margin",
    "customer_satisfaction_score",
    "resolved_by",
]

df = pd.read_parquet(DATA_PATH, columns=columns)

report = []


def add_heading(title):
    """Add a formatted heading to the investigation report."""
    report.append("\n" + "=" * 70)
    report.append(title)
    report.append("=" * 70)


def add_counts(column):
    """Add value counts, including missing values, to the report."""
    report.append(f"\n{column} value counts (including missing):")
    report.append(
        df[column].value_counts(dropna=False).to_string()
    )


# 1. Ticket status distribution
add_heading("1. TICKET STATUS DISTRIBUTION")
add_counts("status")


# 2. Missing resolution fields by status
add_heading("2. MISSING RESOLUTION FIELDS BY STATUS")

for column in [
    "first_resolved_at",
    "resolved_at",
    "resolution_time_hours",
    "resolution_wallclock_hours",
    "resolved_by",
]:
    report.append(f"\nMissing {column} by status:")
    report.append(
        pd.crosstab(
            df["status"],
            df[column].isna(),
            margins=True
        ).to_string()
    )


# 3. Negative resolution times
add_heading("3. NEGATIVE RESOLUTION TIMES")

negative = df[df["resolution_time_hours"] < 0]

report.append(
    f"\nNegative resolution-time records: {len(negative):,}"
)

if len(negative):
    report.append("\nSample negative records:")
    report.append(
        negative[
            [
                "ticket_id",
                "created_at",
                "first_resolved_at",
                "resolved_at",
                "closed_at",
                "status",
                "resolution_time_hours",
                "resolution_wallclock_hours",
                "paused_hours",
            ]
        ].head(20).to_string(index=False)
    )


# 4. Timestamp consistency
for column in [
    "created_at",
    "first_resolved_at",
    "resolved_at",
    "closed_at",
]:
    df[column] = pd.to_datetime(
        df[column],
        errors="coerce",
        utc=True
    )

add_heading("4. TIMESTAMP CONSISTENCY")

for end_column in [
    "first_resolved_at",
    "resolved_at",
    "closed_at",
]:
    valid = (
        df["created_at"].notna()
        & df[end_column].notna()
    )

    invalid = (
        valid
        & (df[end_column] < df["created_at"])
    )

    report.append(
        f"\n{end_column} earlier than created_at: "
        f"{invalid.sum():,}"
    )


# Compare recorded resolution duration with timestamp difference.
valid = (
    df["created_at"].notna()
    & df["resolved_at"].notna()
    & df["resolution_time_hours"].notna()
)

timestamp_hours = (
    df.loc[valid, "resolved_at"]
    - df.loc[valid, "created_at"]
).dt.total_seconds() / 3600

difference = (
    timestamp_hours
    - df.loc[valid, "resolution_time_hours"]
)

report.append(
    "\nTimestamp duration minus resolution_time_hours:"
)

report.append(difference.describe().to_string())


# 5. Escalation reason consistency
add_heading("5. ESCALATION REASON CONSISTENCY")

report.append("\nEscalated flag distribution:")

report.append(
    df["escalated_to_human"]
    .value_counts(dropna=False)
    .to_string()
)

report.append("\nEscalated flag vs escalation reason:")

report.append(
    pd.crosstab(
        df["escalated_to_human"],
        df["escalation_reason"].isna(),
        margins=True
    ).to_string()
)

report.append("\nEscalation reason values:")

report.append(
    df["escalation_reason"]
    .value_counts(dropna=False)
    .to_string()
)


# 6. SLA consistency
add_heading("6. SLA FIELD CONSISTENCY")

report.append("\nSLA breached values:")

report.append(
    df["sla_breached"]
    .value_counts(dropna=False)
    .to_string()
)

report.append("\nSLA breach flag vs breach margin:")

report.append(
    pd.crosstab(
        df["sla_breached"],
        df["sla_breach_margin"].isna(),
        margins=True
    ).to_string()
)

report.append("\nSLA breach margin summary:")

report.append(
    df["sla_breach_margin"].describe().to_string()
)


# 7. Customer satisfaction missingness by status
add_heading("7. CUSTOMER SATISFACTION BY STATUS")

report.append(
    pd.crosstab(
        df["status"],
        df["customer_satisfaction_score"].isna(),
        margins=True
    ).to_string()
)


# Save the investigation report.
output_file = REPORT_DIR / "anomaly_investigation.txt"

output_file.write_text(
    "\n".join(report),
    encoding="utf-8"
)

print("\nInvestigation completed.")
print(f"Report saved to: {output_file}")
print("\n" + "\n".join(report))
