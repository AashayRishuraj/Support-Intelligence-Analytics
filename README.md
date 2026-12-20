# Customer Support Intelligence & Operations Optimization Platform

An end-to-end Data Analytics and Business Intelligence project focused on customer support operations, ticket management, service quality, SLA performance, customer satisfaction, escalation and automation analytics.

## Project Overview

This project analyzes 1.5 million synthetic customer support ticket records using Python, PostgreSQL, SQL and Power BI.

The objective is to transform raw ticket data into meaningful operational insights, identify service-quality patterns, evaluate business KPIs and support data-driven operational decisions.

**Important:** The dataset is synthetic. All findings represent patterns in the supplied simulation and must not be interpreted as actual company performance.

## Technology Stack

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy, SciPy, Matplotlib, Seaborn
- **Database:** PostgreSQL
- **Query Language:** SQL
- **Business Intelligence:** Microsoft Power BI
- **Statistical Analysis:** Kruskal-Wallis, Mann-Whitney U, Dunn's post-hoc testing, correlation analysis
- **Data Format:** Parquet

## Dataset

Source: [Customer Support Ticket Dataset – Hugging Face](https://huggingface.co/datasets/s2pidape/support-ticket-dataset)

Selected configuration: `with_ai`

- Records: 1,500,000
- Original columns: 39
- Processed columns: 52
- Unique ticket IDs: 1,500,000

The source dataset is synthetic and is published under CC BY 4.0 according to its dataset documentation. Refer to the original source for attribution and license terms.

## Project Architecture

1. Dataset retrieval and ingestion.
2. Data profiling and quality assessment.
3. Data cleaning and validation using Python.
4. PostgreSQL database design and ETL loading.
5. SQL-based business and operational analysis.
6. Exploratory and statistical analysis.
7. KPI validation and Power BI reporting.
8. Business findings and operational recommendations.

## Key Analysis Areas

- Ticket volume and operational trends.
- Ticket category, channel and priority distribution.
- First response and resolution time.
- SLA compliance and breach analysis.
- Agent and team-level workload analysis.
- Customer segmentation and satisfaction.
- Escalation and automation patterns.
- Product and issue-level analysis.
- Geographic and regional performance.
- Advanced trends, rankings and Pareto analysis.

## Selected Analytical Findings

The analysis of the synthetic dataset identified:

| Metric | Result |
|---|---:|
| Total tickets | 1,500,000 |
| Average first response time | 2.98 hours |
| Median first response time | 0.45 hours |
| Average resolution time | 12.82 hours |
| Median resolution time | 1.84 hours |
| SLA breach rate | 9.34% |
| Average customer satisfaction | 3.64 / 5 |
| Escalation rate | 30.49% |
| Automation rate | 47.71% |
| Reopened ticket rate | 11.36% |

These results use the project's documented KPI definitions and validation report. Missing statuses and invalid duration values are handled explicitly.

## Data Quality and Statistical Analysis

The project includes:

- Missing-value and duplicate analysis.
- Timestamp validation.
- Negative-duration detection.
- Data-quality flags.
- Pearson and Spearman correlation analysis.
- Non-parametric hypothesis testing.
- Holm-adjusted multiple comparisons.
- Dunn's post-hoc analysis.

Data anomalies are flagged rather than silently corrected or removed.

## Repository Structure

```text
customer-support-intelligence/
├── config/
├── data/
├── database/
│   └── schema/
├── docs/
├── powerbi/
├── reports/
│   ├── analysis/
│   ├── data_quality/
│   └── figures/
├── scripts/
├── sql/
│   ├── analytics/
│   └── validation/
├── src/
│   ├── analytics/
│   ├── cleaning/
│   ├── loading/
│   └── validation/
├── tests/
├── .env.example
├── .gitignore
├── PROJECT_STATUS.md
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd customer-support-intelligence
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the dataset

```bash
python scripts/download_dataset.py
```

### 5. Run data cleaning

```bash
python src/cleaning/clean_dataset.py
```

### 6. Set up PostgreSQL

Create the database `support_intelligence`, then execute:

```text
database/schema/01_create_tables.sql
```

Configure your PostgreSQL connection and run:

```bash
python src/loading/load_to_postgres.py
```

### 7. Explore the analysis

The `sql/analytics/` directory contains the business analysis queries.

The `src/analytics/` directory contains Python EDA and statistical analysis scripts.

## Project Limitations

- The dataset is synthetic, not observed company data.
- The selected configuration does not support a valid human-versus-AI resolution-time comparison.
- Statistical significance does not establish causation.
- Agent ticket counts alone do not establish individual productivity.
- Missing outcome fields are treated as unknown rather than negative outcomes.

## Author

**Aashay Rishuraj**

GitHub: https://github.com/AashayRishuraj

LinkedIn: https://www.linkedin.com/in/aashay-rishuraj

---

This project demonstrates practical skills in Python, SQL, PostgreSQL, data cleaning, exploratory data analysis, statistical testing, KPI development and business intelligence reporting.