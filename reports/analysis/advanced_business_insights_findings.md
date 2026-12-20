# Advanced Business Insights & Analytical Deep Dive

## 1. Objective

This analysis uses advanced SQL techniques to identify ticket demand patterns, operational risks, issue-level performance gaps and potential support bottlenecks.

Ten analytical queries were executed successfully against the PostgreSQL `support_intelligence` database.

## 2. Analytical Findings

### 2.1 Monthly moving average

- A three-month moving average was calculated across 36 months.
- The moving average increased from 27,968 tickets in January 2022 to 51,977 tickets in December 2024.
- The highest monthly moving average was 56,304.33 in May 2024.

**Business implication:** The dataset shows a substantial increase in monthly support demand over the three-year period. Workforce and capacity planning should account for this increase.

### 2.2 Cumulative ticket volume

- Total cumulative ticket volume reached 1,500,000 by December 2024.
- The cumulative result matches the verified fact-table record count.

**Business implication:** Cumulative ticket tracking provides a useful measure of overall workload growth and validates the monthly aggregation.

### 2.3 Category ranking

The highest-volume categories were:

| Rank | Category | Tickets |
|---:|---|---:|
| 1 | Account Management | 144,841 |
| 2 | Data Sync | 143,332 |
| 3 | Onboarding & How-To | 143,063 |
| 4 | Subscription | 143,011 |
| 5 | Billing | 143,000 |

No single category dominates ticket volume. The distribution is relatively balanced.

### 2.4 Pareto analysis

- The top five categories contributed approximately 47.82% of all tickets.
- The top nine categories contributed approximately 83.25%.
- The top ten categories contributed approximately 91.84%.

**Business implication:** Support improvements should not focus exclusively on one or two categories. Several categories contribute meaningfully to overall workload.

### 2.5 Categories with longer resolution times

| Category | Average resolution time |
|---|---:|
| Security | 25.76 hours |
| Refunds | 25.30 hours |
| Bugs & Errors | 15.54 hours |
| Account Management | 13.18 hours |
| Data Sync | 11.84 hours |

Security and Refunds have the highest average resolution times.

**Business implication:** Investigate specialist dependencies, approval processes and issue complexity in these categories.

### 2.6 Ticket volume and SLA risk

Categories with both above-average volume and above-average SLA breach rates:

- Data Sync: 143,332 tickets; 10.22% breach rate.
- Subscription: 143,011 tickets; 9.54% breach rate.

Other important observations:

- Refunds: 21.60% SLA breach rate.
- Security: 19.82%.
- Bugs & Errors: 11.81%.

**Business implication:** Data Sync and Subscription deserve attention because of their combination of substantial demand and above-average SLA risk. Refunds and Security also deserve investigation because of their high breach rates.

### 2.7 High-risk issue types

The highest SLA breach rates among the 20 returned issue types included:

| Issue type | SLA breach rate | Average resolution |
|---|---:|---:|
| Security data breach concern | 64.21% | 50.59 hours |
| Data data corruption | 63.26% | 48.26 hours |
| Refunds chargeback question | 63.05% | 49.55 hours |
| Refunds refund denied appeal | 63.03% | 47.51 hours |
| Billing billing dispute | 61.27% | 47.73 hours |

These issue types also show relatively low average customer satisfaction scores.

**Business implication:** These issues should be prioritized for deeper root-cause investigation, specialist routing and resolution-process review.

### 2.8 Communication channel comparison

| Channel | Average resolution | SLA breach rate |
|---|---:|---:|
| Email | 12.77 hours | 9.31% |
| Chat | 12.89 hours | 9.30% |
| Self-Service | 13.01 hours | 9.54% |
| Phone | 12.68 hours | 9.29% |
| Social Media | 12.72 hours | 9.33% |

Channel-level resolution times and SLA breach rates are relatively close.

**Business implication:** The results do not establish a major channel performance gap. Self-Service has a slightly higher average resolution time and SLA breach rate, which could be investigated further.

### 2.9 Priority and category combinations

The highest SLA breach rates among the returned priority-category combinations included:

- Refunds – Urgent: 65.62%.
- Subscription – Urgent: 52.49%.
- Security – Urgent: 45.23%.
- Billing – Urgent: 38.15%.
- Data Sync – Urgent: 36.50%.

**Business implication:** Urgent Refunds and Subscription tickets are particularly important combinations for management review.

### 2.10 Team-level operational assessment

| Team | Tickets | Average resolution | SLA breach |
|---|---:|---:|---:|
| Security | 83,087 | 33.56 hours | 25.99% |
| Billing | 131,321 | 27.74 hours | 24.95% |
| Engineering | 141,538 | 22.03 hours | 18.89% |
| Tier 2 Support | 225,039 | 21.78 hours | 16.07% |
| Tier 1 Support | 203,362 | 17.51 hours | 10.68% |
| AI Assistant | 715,653 | 1.71 hours | 0.16% |

Security and Billing show the highest average resolution times and SLA breach rates.

**Business implication:** Investigate specialist workload, case complexity, escalation dependencies and workflow delays in Security and Billing.

The AI Assistant handles a large share of ticket assignments. Its results should be analysed separately from human teams because ticket mix and complexity may differ.

## 3. Potential Business Improvement Opportunities

1. Investigate Security and Refunds workflows because of their longer resolution times.
2. Review urgent Refunds and Subscription tickets because of their high SLA breach rates.
3. Investigate Data Sync and Subscription demand because both have high ticket volumes and above-average SLA breach rates.
4. Review specialist capacity and workflow dependencies in Security and Billing teams.
5. Investigate whether Self-Service journeys can be improved to reduce resolution time and SLA risk.

These are opportunities for investigation, not proven root causes or guaranteed improvements.

## 4. SQL Techniques Demonstrated

This group demonstrates:

- Common Table Expressions (CTEs).
- Window functions.
- Three-month moving averages.
- Cumulative sums.
- Ranking with `RANK()`.
- Pareto analysis.
- Conditional aggregation using `FILTER`.
- Percentile calculations using `PERCENTILE_CONT`.
- Multi-table joins.
- Relative threshold classification.
- Operational risk comparisons.

## 5. Methodology and Limitations

- The analysis uses the selected `with_ai` synthetic dataset configuration.
- Resolution-time calculations exclude negative values where explicitly filtered, but the original data is retained.
- SLA breach percentages use the recorded `sla_breached` field rather than recalculating the flag from SLA margin.
- Some SLA and automation fields are missing. Queries that divide by all tickets may therefore dilute percentages because unknown values remain in the denominator.
- Q6 and Q10 use relative averages as screening thresholds. Their classifications are not formal risk models.
- Q10's assessment prioritizes the high-volume condition before the other conditions. A team classified as high volume may not meet all three bottleneck criteria.
- The analysis is descriptive and does not establish causation.
- Agent and team comparisons do not automatically account for case complexity.
- Findings should not be presented as actual company performance.

## 6. Execution Status

- SQL file: `sql/analytics/10_advanced_business_insights.sql`
- Queries executed: 10
- Execution status: Successful
- Monthly moving average: 36 rows
- Cumulative monthly analysis: 36 rows
- Category ranking: 11 rows
- Pareto analysis: 11 rows
- Category resolution ranking: 11 rows
- Category operational priority: 11 rows
- High-risk issue types: 20 rows
- Channel comparison: 5 rows
- Priority-category combinations: 20 rows
- Team operational assessment: 6 rows

## 7. Conclusion

The advanced analysis identifies several areas requiring operational investigation, particularly Security, Refunds, urgent ticket combinations and specialist support teams.

The results demonstrate the use of advanced SQL techniques to move beyond basic descriptive reporting and support more targeted operational decision-making.