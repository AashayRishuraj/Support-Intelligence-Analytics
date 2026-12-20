
import getpass
import sys
from pathlib import Path

import pandas as pd
import pyarrow.parquet as pq
import psycopg2
from psycopg2.extras import execute_values


# ============================================================
# 1. PROJECT CONFIGURATION
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "support_tickets_cleaned.parquet"
)

DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "database": "support_intelligence",
    "user": "postgres",
}

BATCH_SIZE = 10_000


# ============================================================
# 2. DIMENSION CONFIGURATION
# ============================================================

DIMENSION_CONFIG = {
    "category": ("dim_category", "category_name", "category_id"),
    "channel": ("dim_channel", "channel_name", "channel_id"),
    "priority": ("dim_priority", "priority_name", "priority_id"),
    "status": ("dim_status", "status_name", "status_id"),
    "assigned_team": ("dim_team", "team_name", "team_id"),
    "product": ("dim_product", "product_name", "product_id"),
    "region": ("dim_region", "region_name", "region_id"),
    "language": ("dim_language", "language_name", "language_id"),
    "subscription_type": (
        "dim_subscription",
        "subscription_type",
        "subscription_id",
    ),
    "customer_segment": (
        "dim_customer_segment",
        "segment_name",
        "segment_id",
    ),
}


# ============================================================
# 3. QUALITY FLAG MAPPING
# ============================================================

QUALITY_FLAG_MAPPING = {
    "created_at_invalid_flag": "created_at_invalid",
    "first_resolved_at_invalid_flag": "first_resolved_at_invalid",
    "resolved_at_invalid_flag": "resolved_at_invalid",
    "closed_at_invalid_flag": "closed_at_invalid",
    "resolution_time_hours_negative_flag": (
        "resolution_time_hours_negative"
    ),
    "resolution_wallclock_hours_negative_flag": (
        "resolution_wallclock_hours_negative"
    ),
    "first_response_time_hours_negative_flag": (
        "first_response_time_hours_negative"
    ),
    "paused_hours_negative_flag": "paused_hours_negative",
    "resolved_before_created_flag": "resolved_before_created",
    "closed_before_created_flag": "closed_before_created",
    "first_resolved_before_created_flag": (
        "first_resolved_before_created"
    ),
    "csat_missing_flag": "csat_missing",
    "resolution_information_missing_flag": (
        "resolution_information_missing"
    ),
}


# ============================================================
# 4. FACT TABLE COLUMNS
# ============================================================

FACT_COLUMNS = [
    "ticket_id",
    "category_id",
    "channel_id",
    "priority_id",
    "status_id",
    "team_id",
    "assigned_agent_id",
    "resolved_agent_id",
    "product_id",
    "region_id",
    "language_id",
    "subscription_id",
    "segment_id",
    "issue_type_id",
    "issue_description",
    "issue_complexity_score",
    "customer_age",
    "customer_gender",
    "customer_tenure_months",
    "previous_tickets",
    "created_at",
    "first_resolved_at",
    "resolved_at",
    "closed_at",
    "first_response_time_hours",
    "resolution_time_hours",
    "resolution_wallclock_hours",
    "paused_hours",
    "reopen_count",
    "sla_target_hours",
    "sla_breached",
    "sla_breach_margin",
    "auto_resolved",
    "escalated_to_human",
    "escalation_reason",
    "customer_satisfaction_score",
    "resolution_notes",
    "created_at_invalid",
    "first_resolved_at_invalid",
    "resolved_at_invalid",
    "closed_at_invalid",
    "resolution_time_hours_negative",
    "resolution_wallclock_hours_negative",
    "first_response_time_hours_negative",
    "paused_hours_negative",
    "resolved_before_created",
    "closed_before_created",
    "first_resolved_before_created",
    "csat_missing",
    "resolution_information_missing",
]


# ============================================================
# 5. SOURCE PARQUET COLUMNS
# ============================================================

SOURCE_COLUMNS = [
    "ticket_id",
    "category",
    "channel",
    "priority",
    "status",
    "assigned_team",
    "assigned_to",
    "resolved_by",
    "product",
    "region",
    "language",
    "subscription_type",
    "customer_segment",
    "issue_type_id",
    "issue_description",
    "issue_complexity_score",
    "customer_age",
    "customer_gender",
    "customer_tenure_months",
    "previous_tickets",
    "created_at",
    "first_resolved_at",
    "resolved_at",
    "closed_at",
    "first_response_time_hours",
    "resolution_time_hours",
    "resolution_wallclock_hours",
    "paused_hours",
    "reopen_count",
    "sla_target_hours",
    "sla_breached",
    "sla_breach_margin",
    "auto_resolved",
    "escalated_to_human",
    "escalation_reason",
    "customer_satisfaction_score",
    "resolution_notes",
    "created_at_invalid_flag",
    "first_resolved_at_invalid_flag",
    "resolved_at_invalid_flag",
    "closed_at_invalid_flag",
    "resolution_time_hours_negative_flag",
    "resolution_wallclock_hours_negative_flag",
    "first_response_time_hours_negative_flag",
    "paused_hours_negative_flag",
    "resolved_before_created_flag",
    "closed_before_created_flag",
    "first_resolved_before_created_flag",
    "csat_missing_flag",
    "resolution_information_missing_flag",
]


# ============================================================
# 6. FACT TABLE INSERT QUERY
# ============================================================

INSERT_QUERY = """
    INSERT INTO fact_tickets (
        ticket_id,
        category_id,
        channel_id,
        priority_id,
        status_id,
        team_id,
        assigned_agent_id,
        resolved_agent_id,
        product_id,
        region_id,
        language_id,
        subscription_id,
        segment_id,
        issue_type_id,
        issue_description,
        issue_complexity_score,
        customer_age,
        customer_gender,
        customer_tenure_months,
        previous_tickets,
        created_at,
        first_resolved_at,
        resolved_at,
        closed_at,
        first_response_time_hours,
        resolution_time_hours,
        resolution_wallclock_hours,
        paused_hours,
        reopen_count,
        sla_target_hours,
        sla_breached,
        sla_breach_margin,
        auto_resolved,
        escalated_to_human,
        escalation_reason,
        customer_satisfaction_score,
        resolution_notes,
        created_at_invalid,
        first_resolved_at_invalid,
        resolved_at_invalid,
        closed_at_invalid,
        resolution_time_hours_negative,
        resolution_wallclock_hours_negative,
        first_response_time_hours_negative,
        paused_hours_negative,
        resolved_before_created,
        closed_before_created,
        first_resolved_before_created,
        csat_missing,
        resolution_information_missing
    )
    VALUES %s
    ON CONFLICT (ticket_id) DO NOTHING
"""


# ============================================================
# 7. DATA CLEANING HELPER
# ============================================================

def clean_value(value):
    """Convert pandas missing values to Python None."""

    if pd.isna(value):
        return None

    if hasattr(value, "to_pydatetime"):
        return value.to_pydatetime()

    if hasattr(value, "item"):
        return value.item()

    return value


# ============================================================
# 8. LOAD DIMENSION LOOKUP MAPS
# ============================================================

def load_dimension_maps(cursor):
    """Retrieve dimension values and their database IDs."""

    dimension_maps = {}

    for source_column, (table, name_column, id_column) in (
        DIMENSION_CONFIG.items()
    ):
        cursor.execute(
            f"SELECT {name_column}, {id_column} FROM {table}"
        )

        dimension_maps[source_column] = {
            str(name).strip(): identifier
            for name, identifier in cursor.fetchall()
        }

    cursor.execute(
        "SELECT agent_name, agent_id FROM dim_agent"
    )

    agent_map = {
        str(name).strip(): identifier
        for name, identifier in cursor.fetchall()
    }

    dimension_maps["assigned_to"] = agent_map
    dimension_maps["resolved_by"] = agent_map

    return dimension_maps


# ============================================================
# 9. PREPARE FACT RECORDS
# ============================================================

def prepare_fact_rows(dataframe, dimension_maps):
    """Map dimensions and prepare records for PostgreSQL."""

    mapped_columns = {
        "category": "category_id",
        "channel": "channel_id",
        "priority": "priority_id",
        "status": "status_id",
        "assigned_team": "team_id",
        "assigned_to": "assigned_agent_id",
        "resolved_by": "resolved_agent_id",
        "product": "product_id",
        "region": "region_id",
        "language": "language_id",
        "subscription_type": "subscription_id",
        "customer_segment": "segment_id",
    }

    for source_column, destination_column in mapped_columns.items():

        normalized = (
            dataframe[source_column]
            .astype("string")
            .str.strip()
        )

        dataframe[destination_column] = normalized.map(
            dimension_maps[source_column]
        )

        unmatched = normalized.notna() & (
            dataframe[destination_column].isna()
        )

        if unmatched.any():
            examples = normalized[unmatched].unique()[:5].tolist()

            raise ValueError(
                f"Unmatched values in {source_column}: {examples}"
            )

    dataframe.rename(
        columns=QUALITY_FLAG_MAPPING,
        inplace=True,
    )

    rows = []

    for record in dataframe[FACT_COLUMNS].itertuples(
        index=False,
        name=None,
    ):
        rows.append(
            tuple(clean_value(value) for value in record)
        )

    return rows


# ============================================================
# 10. INSERT FACT BATCH
# ============================================================

def insert_fact_batch(cursor, rows):
    """Insert a batch while preventing duplicate ticket IDs."""

    execute_values(
        cursor,
        INSERT_QUERY,
        rows,
        page_size=1000,
    )


# ============================================================
# 11. FOREIGN KEY VALIDATION
# ============================================================

def validate_foreign_keys(cursor):
    """Check that fact-table references have matching dimensions."""

    foreign_key_checks = {
        "category_id": ("dim_category", "category_id"),
        "channel_id": ("dim_channel", "channel_id"),
        "priority_id": ("dim_priority", "priority_id"),
        "status_id": ("dim_status", "status_id"),
        "team_id": ("dim_team", "team_id"),
        "assigned_agent_id": ("dim_agent", "agent_id"),
        "resolved_agent_id": ("dim_agent", "agent_id"),
        "product_id": ("dim_product", "product_id"),
        "region_id": ("dim_region", "region_id"),
        "language_id": ("dim_language", "language_id"),
        "subscription_id": ("dim_subscription", "subscription_id"),
        "segment_id": ("dim_customer_segment", "segment_id"),
    }

    for fact_column, (
        dimension_table,
        dimension_id_column,
    ) in foreign_key_checks.items():

        query = f"""
            SELECT COUNT(*)
            FROM fact_tickets f
            WHERE f.{fact_column} IS NOT NULL
            AND NOT EXISTS (
                SELECT 1
                FROM {dimension_table} d
                WHERE d.{dimension_id_column} = f.{fact_column}
            )
        """

        cursor.execute(query)
        orphan_count = cursor.fetchone()[0]

        if orphan_count:
            raise RuntimeError(
                f"Foreign-key validation failed for {fact_column}: "
                f"{orphan_count} orphan records."
            )

    print("Foreign-key validation successful.")


# ============================================================
# 12. MAIN ETL PIPELINE
# ============================================================

def main():

    print("=" * 65)
    print("CUSTOMER SUPPORT INTELLIGENCE - FACT TABLE LOADING")
    print("=" * 65)

    if not DATA_PATH.exists():
        print("ERROR: Processed dataset not found:", DATA_PATH)
        sys.exit(1)

    parquet_file = pq.ParquetFile(DATA_PATH)
    expected_rows = parquet_file.metadata.num_rows

    print("\nDataset rows:", f"{expected_rows:,}")
    print("Batch size:", f"{BATCH_SIZE:,}")

    missing_columns = (
        set(SOURCE_COLUMNS)
        - set(parquet_file.schema_arrow.names)
    )

    if missing_columns:
        print(
            "\nMissing source columns:",
            sorted(missing_columns),
        )
        sys.exit(1)

    print("\nSource column validation successful.")

    password = getpass.getpass(
        "\nEnter PostgreSQL password: "
    )

    connection = None

    try:

        connection = psycopg2.connect(
            **DB_CONFIG,
            password=password,
        )

        cursor = connection.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM fact_tickets"
        )

        initial_count = cursor.fetchone()[0]

        print(
            "\nExisting fact records:",
            f"{initial_count:,}",
        )

        if initial_count > expected_rows:
            raise RuntimeError(
                "Database contains more records than the source."
            )

        # If the source has already been completely loaded,
        # skip insertion and perform validation only.
        if initial_count == expected_rows:

            print("\nAll source records already exist.")
            print("Skipping data insertion.")
            print("Running validation only...")

        else:

            print("\nLoading dimension lookup maps...")

            dimension_maps = load_dimension_maps(cursor)

            print("Dimension lookup maps loaded.")
            print("\nStarting batch loading...\n")

            processed = 0
            batch_number = 0

            for batch in parquet_file.iter_batches(
                batch_size=BATCH_SIZE,
                columns=SOURCE_COLUMNS,
            ):

                dataframe = batch.to_pandas()

                rows = prepare_fact_rows(
                    dataframe,
                    dimension_maps,
                )

                try:

                    insert_fact_batch(cursor, rows)
                    connection.commit()

                except Exception:

                    connection.rollback()
                    raise

                batch_number += 1
                processed += len(rows)

                print(
                    f"Batch {batch_number:>3} | "
                    f"Processed: {processed:>10,}"
                )

            if processed != expected_rows:
                raise RuntimeError(
                    "Processed row count does not match source."
                )

        # ====================================================
        # FINAL VALIDATION
        # ====================================================

        cursor.execute(
            "SELECT COUNT(*) FROM fact_tickets"
        )
        final_count = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(DISTINCT ticket_id) FROM fact_tickets"
        )
        unique_ticket_count = cursor.fetchone()[0]

        print("\n" + "=" * 65)
        print("FACT TABLE LOADING SUMMARY")
        print("=" * 65)

        print("Source records:", f"{expected_rows:,}")
        print("Total records:", f"{final_count:,}")
        print("Unique ticket IDs:", f"{unique_ticket_count:,}")

        if final_count != expected_rows:
            raise RuntimeError(
                "Database row count does not match source."
            )

        if unique_ticket_count != final_count:
            raise RuntimeError(
                "Duplicate ticket IDs detected."
            )

        validate_foreign_keys(cursor)

        print("\n" + "=" * 65)
        print("ETL PIPELINE COMPLETED SUCCESSFULLY")
        print("=" * 65)

        cursor.close()

    except Exception as error:

        if connection is not None:
            connection.rollback()

        print("\nETL PIPELINE FAILED")
        print("Error:", error)

        sys.exit(1)

    finally:

        if connection is not None:
            connection.close()


if __name__ == "__main__":
    main()
