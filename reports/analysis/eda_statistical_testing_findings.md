
# Statistical Hypothesis Testing — Findings

## 1. Objective

The objective was to statistically investigate differences in customer support metrics across ticket categories, priorities, escalation statuses, support channels, assigned teams and customer segments.

Six hypothesis tests were performed using the cleaned dataset.

Significance level: 0.05.

The Holm correction was applied to control the family-wise error rate across the six tests.

## 2. Summary of Results

| Test | Holm-adjusted p-value | Effect size | Significant |
|---|---:|---:|---|
| Resolution time by category | Below numerical display precision | 0.122157 | Yes |
| Satisfaction by priority | Below numerical display precision | 0.069938 | Yes |
| Resolution time by escalation | Below numerical display precision | 0.773631 | Yes |
| Response time by channel | 0.354077 | 0.000000 | No |
| Complexity by assigned team | Below numerical display precision | 0.381914 | Yes |
| Reopen count by customer segment | 0.112403 | 0.000003 | No |

Note: P-values displayed as zero in the original report are numerical underflow, not literal zero.

## 3. Detailed Findings

### 3.1 Resolution Time by Ticket Category

Test: Kruskal-Wallis.

- H statistic: 164365.825138
- Approximate epsilon-squared: 0.122157
- Statistically significant after Holm correction.

There are statistically significant differences in resolution-time distributions across ticket categories.

Security and Refunds have the highest average resolution durations.

Business implication:

Investigate resolution workflows for Security and Refunds tickets, including specialist dependencies and potential bottlenecks.

### 3.2 Customer Satisfaction by Priority

Test: Kruskal-Wallis.

- H statistic: 94143.315091
- Approximate epsilon-squared: 0.069938
- Statistically significant after Holm correction.

Average satisfaction scores:

| Priority | Mean CSAT |
|---|---:|
| Low | 3.984 |
| Medium | 3.689 |
| High | 3.436 |
| Urgent | 3.115 |

Business implication:

Urgent and High priority tickets deserve further investigation because their satisfaction scores are lower.

### 3.3 Resolution Time by Escalation Status

Test: Mann-Whitney U.

- U statistic: 340234314069
- Rank-biserial effect size: 0.773631
- Statistically significant after Holm correction.

Median resolution time:

| Escalation | Median |
|---|---:|
| Yes | 14.33 hours |
| No | 1.50 hours |

Business implication:

Investigate escalation workflows and specialist dependencies.

Escalated tickets have substantially longer resolution-time distributions.

This does not prove that escalation causes delays because escalated cases may differ in complexity.

### 3.4 Response Time by Support Channel

Test: Kruskal-Wallis.

- H statistic: 4.404047
- Raw p-value: 0.354077
- Approximate epsilon-squared: 0.000000
- Not statistically significant.

Business implication:

The analysis does not provide sufficient evidence of differences in first-response-time distributions across support channels.

### 3.5 Issue Complexity by Assigned Team

Test: Kruskal-Wallis.

- H statistic: 572874.173371
- Approximate epsilon-squared: 0.381914
- Statistically significant after Holm correction.

Average complexity:

| Team | Mean complexity |
|---|---:|
| Engineering | 7.372 |
| Security | 6.882 |
| Billing | 6.116 |
| Tier 2 Support | 6.088 |
| Tier 1 Support | 4.695 |
| AI Assistant | 3.298 |

Business implication:

Support teams handle substantially different complexity profiles.

Performance comparisons should account for differences in ticket complexity and workload composition.

### 3.6 Reopen Count by Customer Segment

Test: Kruskal-Wallis.

- H statistic: 7.553419
- Raw p-value: 0.056202
- Holm-adjusted p-value: 0.112403
- Approximate epsilon-squared: 0.000003
- Not statistically significant.

Business implication:

There is insufficient evidence of differences in reopening distributions across customer segments.

## 4. Overall Business Conclusions

The analysis identified statistically significant differences in:

1. Resolution-time distributions across ticket categories.
2. Customer satisfaction distributions across priority levels.
3. Resolution-time distributions by escalation status.
4. Issue-complexity distributions across assigned teams.

No statistically significant differences were identified in:

1. First-response-time distributions across support channels.
2. Reopening distributions across customer segments.

Effect sizes should be considered alongside statistical significance.

## 5. Limitations

- Statistical significance does not establish causation.
- Kruskal-Wallis does not identify which individual groups differ.
- Post-hoc comparisons are needed after significant Kruskal-Wallis tests.
- Very large sample sizes can produce small p-values.
- Holm correction was applied across six tests.
- P-values displayed as zero represent numerical underflow.
- Missing observations were excluded from relevant tests.
- Negative resolution times were excluded.
- The tests assume independent observations. Repeated tickets from the same customers may violate this assumption.
- The dataset is synthetic.
- Effect sizes are approximate exploratory measures.

## 6. Output Files

- `reports/analysis/eda_statistical_testing.txt`
- `reports/figures/statistical_hypothesis_test_results.png`

## 7. Conclusion

Statistical testing identified meaningful differences in resolution time, customer satisfaction and issue complexity across selected business groups.

These findings provide a stronger statistical foundation for further investigation and future dashboard development.

The results should be interpreted as exploratory evidence, not causal proof.
