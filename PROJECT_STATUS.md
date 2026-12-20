# Project Status

## Current Phase

Phase 7 — Final Integration and GitHub Release Preparation

## Phase 1 — Dataset Research and Feasibility

**Status: COMPLETED**

- Identified primary dataset: `s2pidape/support-ticket-dataset`.
- Reviewed Hugging Face dataset configurations (`humans_only`, `with_ai`).
- Reviewed dataset card, methodology, limitations and CC BY 4.0 attribution.
- Compared alternative datasets and documented trade-offs.
- Selected `with_ai` as the primary synthetic operational scenario.
- Documented dataset limitations and analytical risks.
- Created dataset research and architecture documentation.

## Phase 2 — Data Cleaning and Validation

**Status: COMPLETED**

- Loaded the original 1.5-million-row dataset.
- Preserved the original raw dataset.
- Converted timestamp columns to UTC datetime.
- Created 13 data-quality flags.
- Identified negative duration values.
- Identified timestamp inconsistencies.
- Flagged missing CSAT and resolution information.
- Saved the processed Parquet dataset.
- Generated the cleaning summary report.
- Verified that all 1.5 million records were preserved.
- Confirmed that all 39 original columns remain.
- Completed Flake8 validation.

**Outputs:**
- `data/processed/support_tickets_cleaned.parquet`
- `reports/data_quality/cleaning_summary.txt`

Processed dataset: 1,500,000 rows and 52 columns.

## Phase 3 — PostgreSQL Database and ETL

**Status: COMPLETED**

- Created PostgreSQL database `support_intelligence`.
- Designed dimension and fact tables.
- Implemented the database loading pipeline.
- Loaded 1.5 million ticket records.
- Verified ticket ID uniqueness.
- Verified database table counts and schema.

Database: PostgreSQL 19.0.

## Phase 4 — SQL Business Analysis

**Status: COMPLETED**

- Ticket volume and operational trend analysis.
- Ticket distribution analysis.
- Resolution, response and SLA analysis.
- Agent and team performance analysis.
- Customer behaviour and segmentation analysis.
- Escalation and automation analysis.
- Product and issue-level analysis.
- Geographic and regional analysis.
- Time-based operational analysis.
- Advanced business insights.

Deliverables: 10 SQL business-analysis scripts and supporting validation queries.

## Phase 5 — Python Exploratory and Statistical Analysis

**Status: COMPLETED**

- Dataset overview and exploratory analysis.
- Numerical distribution and outlier analysis.
- Categorical analysis.
- Bivariate analysis.
- Correlation analysis.
- Statistical hypothesis testing.
- Post-hoc analysis and multiple-comparison correction.

Statistical methods include:
- Pearson and Spearman correlation.
- Kruskal-Wallis testing.
- Mann-Whitney U testing.
- Dunn's post-hoc analysis.
- Holm multiple-comparison correction.

## Phase 6 — Power BI Reporting

**Status: DEVELOPED**

- Developed the Power BI project report.
- Prepared the report for operational and business KPI analysis.
- Integrated the project analysis into the reporting workflow.

**Final review activities:**
- Verify all report pages and visual interactions.
- Validate KPI calculations against SQL results.
- Capture final dashboard screenshots.
- Prepare screenshots and report documentation for GitHub.

Main report: `Customer_Support_Intelligence.pbix`

## Phase 7 — Testing and GitHub Release

**Status: IN PROGRESS**

**Completed work:**
- Created the core project directory structure.
- Created `requirements.txt`.
- Created `.env.example`.
- Created `.gitignore`.
- Created the project README.
- Created dataset attribution and research documentation.
- Prepared project architecture documentation.

**Remaining work:**
- Finalize README documentation.
- Execute and document automated tests.
- Finalize remaining project documentation.
- Verify that no credentials or sensitive files are included.
- Handle the large Power BI file using Git LFS or external hosting.
- Initialize the Git repository and push the project to GitHub.

## Important Decisions and Limitations

- Treat the dataset as synthetic; never represent findings as real-world company outcomes.
- Use `with_ai` as the primary synthetic operational scenario.
- `humans_only` timings, SLA and CSAT are copied from the AI world and cannot support human-versus-AI resolution-time comparisons.
- Do not infer contractual SLA policy beyond the supplied `sla_target_hours` and `sla_breached` fields.
- The configurations are documented as row-matched by `ticket_id`; do not treat them as independent samples.
- Investigate negative and extreme durations before excluding or correcting records.
- Avoid using personal-looking fields such as names and emails in public outputs.
- Synthetic identities do not support claims about actual employee productivity or real customer populations.
- Issue descriptions are templated and one-to-one with issue_type_id.
- Resolution notes have limited distinct values and should not be treated as a rich NLP dataset.
- The dataset is stationary and unsuitable for unsupported claims about meaningful concept drift.

## Known Data Quality Issues

- Negative resolution durations exist.
- Timestamp and duration combinations require careful interpretation.
- Missing CSAT values exist.
- Missing resolution information exists.
- Some timestamps appear inconsistent with recorded metrics.
- Data-quality flags are retained to make these issues transparent.

## Test Results

- Flake8 validation passed.
- Data cleaning pipeline completed successfully.
- All 1.5 million records were preserved.
- Ticket ID uniqueness was verified after PostgreSQL loading.
- Full automated unit-test execution is pending.
- Full end-to-end reproducibility from a clean installation is pending.

## Final Release Activities

- Final README review.
- Dataset attribution verification.
- Repository exclusion and security review.
- Power BI file size handling.
- Final dashboard screenshot preparation.
- Automated test execution and documentation.
- GitHub repository publication.
