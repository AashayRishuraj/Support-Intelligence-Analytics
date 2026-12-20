<p align="center">
  <img src="docs/images/project-banner.png"
       alt="Customer Support Intelligence & Analytics"
       width="100%">
</p>

# Customer Support Intelligence & Operations Optimization Platform

An end-to-end Data Analytics and Business Intelligence project focused on customer support operations, ticket management, service quality, SLA performance, customer satisfaction, escalation and automation analytics.

## Project Overview

This project analyzes **1.5 million synthetic customer support ticket records** using Python, PostgreSQL, SQL and Microsoft Power BI.

The objective is to transform raw ticket data into meaningful operational insights, identify service-quality patterns, evaluate business KPIs and support data-driven operational decisions.

**Important:** The dataset is synthetic. All findings represent patterns in the supplied simulation and must not be interpreted as actual company performance.

## Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Statistical Analysis | SciPy |
| Data Visualization | Matplotlib, Seaborn |
| Database | PostgreSQL |
| Query Language | SQL |
| Business Intelligence | Microsoft Power BI |
| Data Format | Parquet |

## Dataset

**Source:** [Customer Support Ticket Dataset – Hugging Face](https://huggingface.co/datasets/s2pidape/support-ticket-dataset)

**Selected configuration:** `with_ai`

| Attribute | Value |
|---|---:|
| Total records | 1,500,000 |
| Original columns | 39 |
| Processed columns | 52 |
| Unique ticket IDs | 1,500,000 |

The source dataset is synthetic and is published under CC BY 4.0 according to its dataset documentation. Refer to the original source for attribution and license terms.

## Project Architecture

The project follows an end-to-end analytics workflow:

1. Dataset retrieval and ingestion.
2. Data profiling and quality assessment.
3. Data cleaning and validation using Python.
4. PostgreSQL database design and ETL loading.
5. SQL-based business and operational analysis.
6. Exploratory data analysis and statistical testing.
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

The analysis of the synthetic dataset identified the following results:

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

## Power BI Dashboard

The project includes **seven interactive Power BI report pages** designed to examine customer support operations from different business perspectives.

### 1. Executive Overview

Provides a high-level summary of customer support operations through key performance indicators and operational metrics.

![Executive Overview](powerbi/screenshots/01_Executive%20Overview.png)

### 2. Ticket & Customer Insights

Analyzes ticket distribution across categories, issue types, customer segments, subscription types and issue complexity.

![Ticket and Customer Insights](powerbi/screenshots/02_Ticket%20%26%20Customer%20Insights.png)

### 3. Service Performance & SLA Analysis

Evaluates first response time, resolution time, SLA breach rates and service performance across priorities and support channels.

![Service Performance and SLA Analysis](powerbi/screenshots/03_Service%20Performance%20%26%20SLA%20Analysis.png)

### 4. Agent & Team Performance

Examines ticket assignments, recorded resolutions, team-level resolution times and SLA breach patterns.

![Agent and Team Performance](powerbi/screenshots/04_Agent%20%26%20Team%20Performance%20Analysis.png)

### 5. Escalation & Automation Analysis

Analyzes escalation patterns, automation rates and operational metrics across ticket priorities and categories.

![Escalation and Automation Analysis](powerbi/screenshots/05_Escalation%20%26%20Automation%20Analysis.png)

### 6. Customer Experience & Satisfaction

Evaluates customer satisfaction scores, CSAT response coverage, reopened tickets and satisfaction trends.

![Customer Experience and Satisfaction](powerbi/screenshots/06_Customer%20Experience%20%26%20Satisfaction%20Analysis.png)

### 7. Product & Regional Performance

Compares ticket volumes, resolution times and SLA breach rates across products and geographical regions.

![Product and Regional Performance](powerbi/screenshots/07_Product%20%26%20Regional%20Performance%20Analysis.png)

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

## SQL Business Analysis

The SQL analysis layer contains ten business-focused analytical scripts and a KPI validation script.

The analysis covers:

- Ticket volume and trends.
- Ticket distribution.
- Resolution, response time and SLA.
- Agent and team performance.
- Customer behaviour and segmentation.
- Escalation and automation.
- Product and issue-level performance.
- Geographic and regional analysis.
- Time-based operational trends.
- Advanced business insights.

## Repository Structure

```text
customer-support-intelligence/
│
├── config/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── powerbi/
│
├── database/
│   └── schema/
│
├── docs/
│
├── powerbi/
│   └── screenshots/
│
├── reports/
│   ├── analysis/
│   ├── data_quality/
│   └── figures/
│
├── scripts/
│
├── sql/
│   ├── analytics/
│   └── validation/
│
├── src/
│   ├── analytics/
│   ├── cleaning/
│   ├── loading/
│   └── validation/
│
├── tests/
│
├── .env.example
├── .gitignore
├── PROJECT_STATUS.md
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/AashayRishuraj/Support-Intelligence-Analytics.git
cd Support-Intelligence-Analytics
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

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

Create a PostgreSQL database named `support_intelligence`.

Execute the database schema:

```text
database/schema/01_create_tables.sql
```

Configure the PostgreSQL connection using the required environment variables and run:

```bash
python src/loading/load_to_postgres.py
```

### 7. Explore the analysis

- The `sql/analytics/` directory contains business analysis queries.
- The `sql/validation/` directory contains KPI validation queries.
- The `src/analytics/` directory contains Python EDA and statistical analysis scripts.
- The `reports/` directory contains analytical findings, data-quality reports and visualizations.
- The `powerbi/screenshots/` directory contains dashboard screenshots.

## Project Limitations

- The dataset is synthetic, not observed company data.
- The selected configuration does not support a valid human-versus-AI resolution-time comparison.
- Statistical significance does not establish causation.
- Agent ticket counts alone do not establish individual productivity.
- Missing outcome fields are treated as unknown rather than negative outcomes.
- Data anomalies and inconsistencies are documented and should be considered when interpreting results.

## Author

**Aashay Rishuraj**

- GitHub: [AashayRishuraj](https://github.com/AashayRishuraj)
- LinkedIn: [Aashay Rishuraj](https://www.linkedin.com/in/aashay-rishuraj)

---

This project demonstrates practical skills in Python, SQL, PostgreSQL, data cleaning, exploratory data analysis, statistical testing, KPI development, ETL workflows and business intelligence reporting.