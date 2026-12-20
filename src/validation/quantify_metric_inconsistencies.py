
from pathlib import Path

import pandas as pd


DATA_PATH = Path("data/raw/with_ai_train.parquet")
OUTPUT_DIR = Path("reports/data_quality")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

columns = [
    "ticket_id",
    "created_at",
    "resolved_at",
    "resolution_time_hours",
    "resolution_wallclock_hours",
    "paused_hours",
    "sla_target_hours",
    "sla_breach_margin",
    "sla_breached",
]

df = pd.read_parquet(DATA_PATH, columns=columns)

df["created_at"] = pd.to_datetime(
    df["created_at"], errors="coerce", utc=True
)

df["resolved_at"] = pd.to_datetime(
    df["resolved_at"], errors="coerce", utc=True
)

# Calculate timestamp-derived resolution duration.
df["timestamp_duration"] = (
    df["resolved_at"] - df["created_at"]
).dt.total_seconds() / 3600

# Test relationship between wall-clock and timestamps.
df["wallclock_timestamp_diff"] = (
    df["resolution_wallclock_hours"]
    - df["timestamp_duration"]
).abs()

# Test possible SLA margin formula.
df["calculated_sla_margin"] = (
    df["sla_target_hours"] - df["resolution_time_hours"]
)

df["sla_margin_difference"] = (
    df["sla_breach_margin"] - df["calculated_sla_margin"]
).abs()

# Test SLA flag against margin sign.
df["expected_sla_flag"] = df["sla_breach_margin"].apply(
    lambda x: (
        "Yes" if pd.notna(x) and x < 0
        else ("No" if pd.notna(x) else None)
    )
)

valid_flags = df["sla_breached"].isin(["Yes", "No"])
valid_margin = df["sla_breach_margin"].notna()

df["sla_flag_mismatch"] = (
    valid_flags
    & valid_margin
    & (df["sla_breached"] != df["expected_sla_flag"])
)

# Identify negative durations.
df["negative_resolution"] = (
    df["resolution_time_hours"] < 0
)

df["negative_timestamp_duration"] = (
    df["timestamp_duration"] < 0
)

report = []


def section(title):
    """Add a formatted section heading to the report."""
    report.append("\n" + "=" * 65)
    report.append(title)
    report.append("=" * 65)


section("1. WALL-CLOCK VS TIMESTAMP CONSISTENCY")

valid = df["wallclock_timestamp_diff"].dropna()

report.append(f"Comparable records: {len(valid):,}")

report.append(
    f"Difference <= 0.01 hours: {(valid <= 0.01).sum():,}"
)

report.append(
    f"Difference > 0.01 hours: {(valid > 0.01).sum():,}"
)

report.append("\nAbsolute difference summary:")
report.append(valid.describe().to_string())


section("2. SLA MARGIN FORMULA CONSISTENCY")

valid = df["sla_margin_difference"].dropna()

report.append(f"Comparable records: {len(valid):,}")

report.append(
    f"Formula difference <= 0.02 hours: {(valid <= 0.02).sum():,}"
)

report.append(
    f"Formula difference > 0.02 hours: {(valid > 0.02).sum():,}"
)

report.append("\nFormula difference summary:")
report.append(valid.describe().to_string())


section("3. SLA FLAG VS MARGIN SIGN")

report.append("\nCross-tabulation:")

report.append(
    pd.crosstab(
        df["sla_breached"],
        df["expected_sla_flag"],
        margins=True
    ).to_string()
)

report.append(
    f"\nTotal flag mismatches: "
    f"{df['sla_flag_mismatch'].sum():,}"
)


section("4. NEGATIVE DURATION COUNTS")

report.append(
    f"Negative resolution_time_hours: "
    f"{df['negative_resolution'].sum():,}"
)

report.append(
    f"Negative timestamp-derived duration: "
    f"{df['negative_timestamp_duration'].sum():,}"
)


section("5. EXAMPLE SLA FLAG MISMATCHES")

mismatches = df[df["sla_flag_mismatch"]]

report.append(
    mismatches[
        [
            "ticket_id",
            "resolution_time_hours",
            "sla_target_hours",
            "sla_breach_margin",
            "expected_sla_flag",
            "sla_breached",
        ]
    ].head(30).to_string(index=False)
)


section("6. EXAMPLE SLA MARGIN FORMULA MISMATCHES")

formula_mismatches = df[
    df["sla_margin_difference"] > 0.02
]

report.append(
    formula_mismatches[
        [
            "ticket_id",
            "resolution_time_hours",
            "sla_target_hours",
            "sla_breach_margin",
            "calculated_sla_margin",
            "sla_margin_difference",
        ]
    ].head(30).to_string(index=False)
)


# Save investigation report.
output = OUTPUT_DIR / "metric_inconsistency_counts.txt"

output.write_text(
    "\n".join(report),
    encoding="utf-8"
)

print("Investigation completed.")
print(f"Report saved to: {output}")
print("\n".join(report))
