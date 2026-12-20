
from pathlib import Path
import pandas as pd

DATA_PATH = Path("data/raw/with_ai_train.parquet")
OUTPUT_DIR = Path("reports/data_quality")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

columns = [
    "ticket_id",
    "created_at",
    "first_resolved_at",
    "resolved_at",
    "closed_at",
    "resolution_time_hours",
    "resolution_wallclock_hours",
    "paused_hours",
    "sla_target_hours",
    "sla_breach_margin",
    "sla_breached",
]

df = pd.read_parquet(DATA_PATH, columns=columns)

for col in [
    "created_at",
    "first_resolved_at",
    "resolved_at",
    "closed_at",
]:
    df[col] = pd.to_datetime(df[col], errors="coerce", utc=True)

# Calculate elapsed time from creation to resolution.
df["timestamp_resolution_hours"] = (
    df["resolved_at"] - df["created_at"]
).dt.total_seconds() / 3600

# Compare resolution metrics.
df["wallclock_minus_resolution"] = (
    df["resolution_wallclock_hours"]
    - df["resolution_time_hours"]
)

df["wallclock_minus_timestamp"] = (
    df["resolution_wallclock_hours"]
    - df["timestamp_resolution_hours"]
)

df["timestamp_minus_resolution"] = (
    df["timestamp_resolution_hours"]
    - df["resolution_time_hours"]
)

# Check whether paused hours explain any difference.
df["timestamp_minus_paused"] = (
    df["timestamp_resolution_hours"] - df["paused_hours"]
)

# Test possible SLA margin definitions.
df["resolution_minus_target"] = (
    df["resolution_time_hours"] - df["sla_target_hours"]
)

df["wallclock_minus_target"] = (
    df["resolution_wallclock_hours"] - df["sla_target_hours"]
)

df["timestamp_minus_target"] = (
    df["timestamp_resolution_hours"] - df["sla_target_hours"]
)

# Create comparison report.
metrics = [
    "resolution_time_hours",
    "resolution_wallclock_hours",
    "timestamp_resolution_hours",
    "paused_hours",
    "sla_target_hours",
    "sla_breach_margin",
    "wallclock_minus_resolution",
    "wallclock_minus_timestamp",
    "timestamp_minus_resolution",
    "timestamp_minus_paused",
    "resolution_minus_target",
    "wallclock_minus_target",
    "timestamp_minus_target",
]

report = []

report.append("METRIC DISTRIBUTIONS")

report.append(
    df[metrics].describe().round(3).to_string()
)

report.append("\n\nSLA BREACH FLAG DISTRIBUTION")

report.append(
    df["sla_breached"].value_counts(dropna=False).to_string()
)

report.append("\n\nSLA FLAG VS POSSIBLE MARGIN RELATIONSHIPS")

for col in [
    "sla_breach_margin",
    "resolution_minus_target",
    "wallclock_minus_target",
    "timestamp_minus_target",
]:
    report.append(f"\n{col} by sla_breached:")
    report.append(
        df.groupby("sla_breached", dropna=False)[col]
        .agg(["count", "mean", "median", "min", "max"])
        .round(3)
        .to_string()
    )

report.append("\n\nSAMPLE SLA RECORDS")

report.append(
    df[
        [
            "ticket_id",
            "resolution_time_hours",
            "resolution_wallclock_hours",
            "timestamp_resolution_hours",
            "paused_hours",
            "sla_target_hours",
            "sla_breach_margin",
            "sla_breached",
        ]
    ].sample(25, random_state=42).to_string(index=False)
)

output = OUTPUT_DIR / "metric_definition_investigation.txt"
output.write_text("\n".join(report), encoding="utf-8")

print("Metric investigation completed.")
print(f"Report saved to: {output}")
