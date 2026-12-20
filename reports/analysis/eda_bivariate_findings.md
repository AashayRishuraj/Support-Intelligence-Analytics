
# Bivariate Analysis — Business Findings

## 1. Objective

The objective of this analysis was to investigate relationships between categorical variables and numerical business metrics.

Six analyses were performed using 1,500,000 synthetic customer support ticket records.

## 2. Ticket Category vs Resolution Time

Security tickets had the highest average resolution time at 25.76 hours, followed by Refunds at 25.30 hours.

Refunds also had a high median resolution time of 10.54 hours.

Integrations & API had the lowest average resolution time at 6.17 hours.

Several categories showed substantial differences between their mean and median resolution times, indicating right-skewed distributions and extreme observations.

### Business implication

Security and Refunds should be prioritised for further investigation into resolution workflows, specialist dependencies and potential process bottlenecks.

## 3. Ticket Priority vs Customer Satisfaction

Average customer satisfaction scores:

| Priority | Average CSAT |
|---|---:|
| Low | 3.984 |
| Medium | 3.689 |
| High | 3.436 |
| Urgent | 3.115 |

Satisfaction scores decrease across increasing priority levels.

### Business implication

Urgent and High priority tickets deserve additional investigation to understand the reasons behind lower satisfaction.

This relationship does not establish that ticket priority causes lower satisfaction.

## 4. Escalation Status vs Resolution Time

| Escalation Status | Average Resolution | Median Resolution |
|---|---:|---:|
| Yes | 30.533 hours | 14.330 hours |
| No | 5.057 hours | 1.500 hours |

Escalated tickets have substantially longer resolution durations.

The results may reflect differences in issue complexity, specialist requirements and case mix.

There are 152,745 tickets with missing escalation status. These records must not be classified as non-escalated.

### Business implication

Investigate escalation workflows, specialist dependencies and the handling of complex tickets.

## 5. Support Channel vs First Response Time

| Channel | Average Response Time |
|---|---:|
| Self-Service | 3.014 hours |
| Social Media | 2.995 hours |
| Phone | 2.983 hours |
| Chat | 2.977 hours |
| Email | 2.977 hours |

Differences between channels are relatively small.

All channels have a median first response time of 0.45 hours.

### Business implication

Channel-level response times appear relatively similar in this dataset. Further investigation should consider ticket complexity and channel-specific definitions before recommending operational changes.

## 6. Assigned Team vs Issue Complexity

| Team | Average Complexity |
|---|---:|
| Engineering | 7.372 |
| Security | 6.882 |
| Billing | 6.116 |
| Tier 2 Support | 6.087 |
| Tier 1 Support | 4.695 |
| AI Assistant | 3.298 |

Engineering has the highest average issue complexity, while AI Assistant has the lowest.

### Business implication

The findings suggest different complexity profiles across support teams.

Team performance comparisons should account for differences in ticket complexity and workload composition.

## 7. Customer Segment vs Reopening

| Customer Segment | Average Reopen Count |
|---|---:|
| Corporate | 0.313 |
| Individual | 0.312 |
| Small Business | 0.310 |
| Enterprise | 0.306 |

Average reopening counts are very similar across all four customer segments.

### Business implication

Customer segment does not appear to be a major differentiator in reopening frequency based on these averages.

## 8. Data Quality and Limitations

- Negative resolution times were excluded from resolution-time calculations.
- Missing numerical and categorical values were excluded from the relevant grouped analyses.
- Escalation status has missing observations.
- The dataset is synthetic and does not represent verified company performance.
- Differences between averages do not establish causation.
- Team comparisons should account for differences in case complexity.
- The analysis uses descriptive statistics and does not establish statistical significance.

## 9. Generated Outputs

### Visualizations

- `resolution_time_by_category.png`
- `satisfaction_by_priority.png`
- `resolution_time_by_escalation.png`
- `response_time_by_channel.png`
- `complexity_by_team.png`
- `reopen_count_by_segment.png`

### Numerical Report

- `reports/analysis/eda_bivariate_analysis.txt`

## 10. Conclusion

The bivariate analysis identified important differences in resolution time across ticket categories and escalation statuses, as well as satisfaction differences across priority levels.

It also identified different issue-complexity profiles across support teams.

These findings provide useful directions for operational investigation and future Power BI dashboard development.
