
"""Download the synthetic support-ticket dataset's AI-assisted configuration.

Run from the repository root:
    python scripts/download_dataset.py
"""

from pathlib import Path

from datasets import load_dataset

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

DATASET_ID = "s2pidape/support-ticket-dataset"
CONFIG = "with_ai"


def main() -> None:
    print(
        f"Loading {DATASET_ID!r}, "
        f"configuration={CONFIG!r} ..."
    )

    dataset = load_dataset(
        DATASET_ID,
        CONFIG,
        split="train",
    )

    output = RAW_DIR / "with_ai_train.parquet"
    dataset.to_parquet(str(output))

    print(
        f"Saved {len(dataset):,} rows and "
        f"{len(dataset.column_names)} columns to {output}"
    )

    print(
        "Source is synthetic. Do not present results "
        "as real-world company performance."
    )


if __name__ == "__main__":
    main()
