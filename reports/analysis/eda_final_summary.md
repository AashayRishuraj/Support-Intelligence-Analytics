
# Customer Support Intelligence & Operations Optimization Platform
# Exploratory Data Analysis — Final Summary

## 1. Executive Overview

The exploratory data analysis examined 1,500,000 customer support ticket records containing 52 columns, including original dataset fields and additional data-quality flags.

The objective was to understand ticket distributions, operational performance, customer satisfaction, escalation patterns, automation, team workload and relationships between important variables.

The analysis combined:
- Descriptive statistics.
- Categorical and numerical analysis.
- Correlation analysis.
- Bivariate analysis.
- Statistical hypothesis testing.
- Dunn's post-hoc pairwise comparisons.
- SQL-based business analysis.

The dataset is synthetic. Findings describe the supplied dataset and should not be presented as verified performance of a real company.

## 2. Dataset Quality and Preparation

- Total records: 1,500,000.
- Original columns: 39.
- Processed columns: 52.
- Duplicate ticket IDs: 0.
- Fully duplicated records: 0.
- Unique ticket IDs: 1,500,000.

Important data-quality observations:

- 152,745 records have missing resolution information.
- 153,944 records have missing customer satisfaction scores.
- 1,797 records contain negative resolution durations.
- 4,496 records have closed timestamps before ticket creation.
- 4,349 records have first-resolution timestamps before ticket creation.
- 1,802 records have resolution timestamps before ticket creation.

Data preparation preserved original values and added quality flags rather than silently correcting or deleting anomalies.

## 3. Ticket Volume and Distribution

- Total tickets: 1,500,000.
- Email and Chat together account for approximately 64% of tickets.
- Medium priority is the largest priority group.
- Closed status accounts for approximately 89.39% of records.
- North America contributes approximately 33.93% of ticket volume.

Monthly ticket volume increased across the three-year dataset.

May 2024 recorded the highest monthly volume at 56,968 tickets.

The distribution across the 11 ticket categories is relatively balanced, with Account Management having the highest volume.

## 4. Resolution, Response and SLA

- Average first response time: approximately 2.98 hours.
- Median first response time: 0.45 hours.
- Average non-negative resolution time: approximately 12.82 hours.
- Median resolution time: approximately 1.84 hours.
- Overall recorded SLA breach rate: approximately 9.34%.

Security and Refunds have the highest average resolution durations.

Urgent tickets have the highest recorded SLA breach rate at approximately 33.35%.

Customer satisfaction decreases across higher priority levels in the descriptive analysis.

## 5. Agent and Team Analysis

AI Assistant accounts for approximately 47.71% of assigned tickets.

Average resolution durations differ considerably across teams:

- AI Assistant: 1.71 hours.
- Tier 1 Support: 17.51 hours.
- Tier 2 Support: 21.78 hours.
- Engineering: 22.03 hours.
- Billing: 27.74 hours.
- Security: 33.56 hours.

Security and Billing also have relatively high recorded SLA breach rates.

These comparisons should account for differences in workload, ticket complexity and case composition. Ticket volume alone is not a measure of individual productivity.

## 6. Customer Behaviour and Segmentation

The four customer segments have relatively balanced ticket volumes.

Average customer satisfaction is approximately 3.63–3.64 across segments.

Reopening rates are also similar, ranging approximately from 11.26% to 11.45%.

The source-provided previous_tickets field was used as a historical activity attribute. It was not treated as a verified distinct-customer identifier.

## 7. Escalation and Automation

- Recorded escalated tickets: 410,785.
- Recorded non-escalated tickets: 936,470.
- Missing escalation status: 152,745.
- Recorded automated resolutions: 642,710.
- Recorded non-automated resolutions: 704,545.
- Missing automation status: 152,745.

Escalation rates increase with issue complexity.

The average resolution time for escalated tickets is approximately 30.53 hours, compared with 5.06 hours for non-escalated tickets.

This is an association and does not establish that escalation causes longer resolution times.

## 8. Product and Issue Analysis

Product ticket volumes are distributed relatively evenly across the six products.

The highest average resolution durations are observed for API Platform and Analytics Suite, although differences between products are small.

Frequently occurring issue types include:

- data_sync_status_check
- subscription_auto_renew_off
- subscription_unexpected_renewal
- authentication_account_locked
- data_partial_sync

Security-related and data-corruption issue types appear among the high-SLA-risk issues identified in the advanced SQL analysis.

## 9. Geographic Analysis

North America has the largest ticket volume, followed by Europe and Asia.

Average resolution durations and customer satisfaction are relatively similar across regions.

Regional channel distributions and ticket complexity are also broadly similar.

The findings do not establish that geographic location causes operational differences.

## 10. Time-Based Trends

Ticket volume increases across the three-year period.

The highest monthly ticket volume is observed in May 2024.

Weekday ticket volume is considerably higher than weekend volume.

The highest recorded hourly ticket volume occurs at 17:00 in the stored timestamp convention.

Late-2024 declines in recorded escalation, automation and SLA breach rates require further investigation.

These patterns may be affected by synthetic data-generation behaviour and missing status information.

## 11. Correlation Analysis

Notable Pearson correlations include:

- Wall-clock resolution time and paused hours: +0.6944.
- Customer satisfaction and complexity: -0.4519.
- Wall-clock resolution time and reopen count: +0.4247.
- Resolution time and wall-clock resolution time: +0.4136.

Notable Spearman correlations include:

- First response time and resolution time: +0.9368.
- Resolution time and complexity: +0.6864.
- First response time and complexity: +0.6722.
- Resolution time and satisfaction: -0.5331.

These relationships are associations, not evidence of causation.

## 12. Statistical Hypothesis Testing

Six statistical tests were conducted.

Four showed statistically significant differences after Holm correction:

1. Resolution time across ticket categories.
2. Satisfaction across priority levels.
3. Resolution time across escalation statuses.
4. Issue complexity across assigned teams.

Two did not show statistically significant differences:

1. First response time across support channels.
2. Reopen count across customer segments.

## 13. Post-Hoc Pairwise Analysis

Dunn's test with Holm correction was used for three significant Kruskal-Wallis tests.

A total of 76 comparisons were conducted.

| Analysis | Significant comparisons |
|---|---:|
| Resolution time by category | 54 of 55 |
| Satisfaction by priority | 6 of 6 |
| Complexity by assigned team | 14 of 15 |
| Total | 74 of 76 |

Non-significant comparisons:

- Billing vs Integrations & API for resolution-time distribution.
- Billing vs Tier 2 Support for issue-complexity distribution.

Displayed zero p-values represent numerical underflow rather than literal zero.

## 14. Important Analytical Limitations

1. The dataset is synthetic.
2. Missing values must not automatically be interpreted as negative outcomes.
3. Negative resolution times were excluded from relevant duration analyses.
4. Closed status must not automatically be treated as successful resolution.
5. The dataset does not support a verified AI-versus-human comparison because only the with_ai configuration was selected.
6. Customer email and name should not be assumed to be reliable stable customer identifiers.
7. Agent productivity cannot be established from ticket counts alone.
8. Statistical significance does not establish causation.
9. Large sample sizes can make small differences statistically significant.
10. The stored timestamp convention should be verified before presenting hourly trends as local time.
11. The source's SLA fields contain documented inconsistencies.
12. Late-2024 changes in operational indicators require further validation.

## 15. Recommended Areas for Further Business Investigation

1. Investigate long resolution durations in Security and Refunds.
2. Examine lower satisfaction scores for Urgent and High priority tickets.
3. Review complexity differences between support teams.
4. Investigate escalation patterns for high-complexity tickets.
5. Examine the late-2024 decline in recorded automation and escalation rates.
6. Review SLA data-quality inconsistencies before using SLA metrics for operational decisions.
7. Explore whether resolution workflows can be improved for tickets with repeated reopening.

## 16. EDA Deliverables

The following analysis reports and visual outputs were produced:

- eda_dataset_overview.txt
- eda_categorical_distribution.txt
- eda_numerical_distribution.txt
- eda_correlation_analysis.txt
- eda_bivariate_analysis.txt
- eda_statistical_testing.txt
- eda_posthoc_analysis.txt

Supporting visualizations are stored in:

reports/figures/

## 17. Final Conclusion

The EDA phase identified important patterns in ticket volume, resolution performance, customer satisfaction, escalation, automation, team complexity and operational trends.

The combination of descriptive analysis, SQL analytics and statistical testing provides a foundation for developing an evidence-based customer support intelligence dashboard.

The next phase will translate these findings into business-facing metrics, visualizations and actionable insights using Power BI.
