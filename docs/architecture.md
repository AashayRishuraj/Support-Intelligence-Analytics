# Initial Architecture and Data Design

## Pipeline

1. Source retrieval from the versioned Hugging Face dataset repository.
2. Preserve original Parquet files in `data/raw/` and record source revision/checksum.
3. Profile raw schema, nulls, duplicate keys, categorical domains, timestamp validity and numeric ranges.
4. Clean into separate processed tables with an auditable transformation log.
5. Load validated data into PostgreSQL staging tables, then curated analytical tables/views.
6. Build SQL KPI and diagnostic queries.
7. Export star-schema-friendly data for Power BI; retain a documented semantic model.
8. Validate SQL, Python and DAX metrics against common test cases.

## Provisional grain

The source appears to have one row per support ticket (`ticket_id`). This is provisional until uniqueness and data-card documentation are verified.

## Provisional logical model

- `fact_ticket`: one row per ticket, with created/response/resolution timestamps, duration measures, priority, status, SLA, escalation, reopen and CSAT attributes.
- `dim_customer`: customer attributes only if stable customer identifiers and deduplication rules can be established. Avoid using email/name as public identifiers.
- `dim_agent`: assigned/resolved agent attributes if the source definitions support a meaningful agent key.
- `dim_team`: assigned team.
- `dim_category`: category and issue type.
- `dim_channel`: communication channel.
- `dim_date`: calendar attributes, with role-playing date relationships as appropriate.

This model is intentionally provisional. We will not split dimensions or assert relationships until key uniqueness and functional dependencies are measured.

## Core controls

- Immutable raw layer.
- Explicit data dictionary and metric definitions.
- Null-aware KPI denominators.
- Separate wall-clock and net resolution duration where both exist.
- Negative duration quarantine pending investigation.
- Synthetic-data disclosure in every public-facing report.
