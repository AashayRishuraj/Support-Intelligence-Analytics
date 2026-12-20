
from pathlib import Path

import pandas as pd

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "with_ai_train.parquet"
REPORT_DIR = PROJECT_ROOT / "reports" / "data_quality"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 70)
print("CUSTOMER SUPPORT DATASET - INITIAL PROFILING")
print("=" * 70)

# Load dataset
df = pd.read_parquet(DATA_PATH)

# 1. Dataset dimensions
print("\n1. DATASET DIMENSIONS")
print(f"Rows: {df.shape[0]:,}")
print(f"Columns: {df.shape[1]}")

# 2. Column names and data types
print("\n2. COLUMN INFORMATION")
print(df.dtypes.to_string())

# 3. Missing values
print("\n3. MISSING VALUE ANALYSIS")

missing = pd.DataFrame({
    "column": df.columns,
    "missing_count": df.isna().sum().values,
    "missing_percentage": (
        df.isna().mean().values * 100
    ).round(2)
})

missing = missing.sort_values(
    "missing_percentage",
    ascending=False
)

print(missing.to_string(index=False))

missing.to_csv(
    REPORT_DIR / "missing_values.csv",
    index=False
)

# 4. Duplicate records
print("\n4. DUPLICATE ANALYSIS")
print(f"Full duplicate rows: {df.duplicated().sum():,}")

if "ticket_id" in df.columns:
    print(
        "Duplicate ticket IDs:",
        f"{df['ticket_id'].duplicated().sum():,}"
    )

# 5. Memory usage
print("\n5. MEMORY USAGE")
print(
    f"{df.memory_usage(deep=True).sum() / 1024**2:.2f} MB"
)

# 6. Sample records
print("\n6. SAMPLE RECORDS")
print(df.head(5).to_string())

# 7. Categorical column analysis
print("\n7. UNIQUE VALUE COUNTS")

for column in df.select_dtypes(
    include=["object", "category", "string"]
).columns:

    print(f"\n{column}:")
    print(df[column].nunique(dropna=True), "unique values")

# 8. Numeric summary
print("\n8. NUMERICAL SUMMARY")
print(df.describe(include="number").T.to_string())

# 9. Save general report
with open(
    REPORT_DIR / "initial_profile.txt",
    "w",
    encoding="utf-8"
) as report:

    report.write(f"Rows: {df.shape[0]:,}\n")
    report.write(f"Columns: {df.shape[1]}\n")
    report.write(
        f"Duplicate rows: {df.duplicated().sum():,}\n"
    )
    report.write(
        f"Memory MB: "
        f"{df.memory_usage(deep=True).sum() / 1024**2:.2f}\n"
    )
    report.write("\nDATA TYPES\n")
    report.write(df.dtypes.to_string())
    report.write("\n\nNUMERICAL SUMMARY\n")
    report.write(df.describe(include="number").T.to_string())

print("\n" + "=" * 70)
print("INITIAL PROFILING COMPLETED")
print(f"Reports saved to: {REPORT_DIR}")
print("=" * 70)
