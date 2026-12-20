import pandas as pd

file_path = "data/processed/support_tickets_cleaned.parquet"

df = pd.read_parquet(
    file_path,
    columns=["assigned_to", "resolved_by"]
)

assigned = set(df["assigned_to"].dropna().unique())
resolved = set(df["resolved_by"].dropna().unique())

print("Assigned agents:", len(assigned))
print("Resolved by:", len(resolved))

print("\nNames present in both columns:")
print(sorted(assigned.intersection(resolved)))

print("\nOnly in assigned_to:")
print(sorted(assigned - resolved))

print("\nOnly in resolved_by:")
print(sorted(resolved - assigned))
