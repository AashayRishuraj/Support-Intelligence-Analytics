
# Post-Hoc Pairwise Analysis — Findings

## 1. Objective

The objective was to identify specific group-level differences following significant Kruskal-Wallis tests.

Dunn's pairwise post-hoc test was performed with Holm multiple-testing correction.

Three analyses were conducted:

1. Resolution time by ticket category.
2. Customer satisfaction by priority.
3. Issue complexity by assigned team.

A total of 76 pairwise comparisons were performed.

## 2. Overall Results

| Analysis | Comparisons | Significant | Not Significant |
|---|---:|---:|---:|
| Resolution time by category | 55 | 54 | 1 |
| Satisfaction by priority | 6 | 6 | 0 |
| Complexity by assigned team | 15 | 14 | 1 |
| Total | 76 | 74 | 2 |

## 3. Resolution Time by Category

Dunn's test identified significant differences in 54 of the 55 category pairs.

The only non-significant comparison was:

- Billing vs Integrations & API.
- Holm-adjusted p-value: 0.12567266.

Mean resolution times:

| Category | Mean Resolution Time |
|---|---:|
| Security | 25.76 hours |
| Refunds | 25.30 hours |
| Bugs & Errors | 15.54 hours |
| Account Management | 13.18 hours |
| Data Sync | 11.84 hours |
| Billing | 10.44 hours |
| Subscription | 10.27 hours |
| Authentication & Access | 8.49 hours |
| Performance | 8.27 hours |
| Onboarding & How-To | 7.76 hours |
| Integrations & API | 6.17 hours |

Business interpretation:

Resolution-time distributions differ across almost all ticket categories.

Security and Refunds should be investigated further because they have the highest average resolution durations.

## 4. Satisfaction by Priority

All six priority comparisons were statistically significant after Holm correction.

Mean satisfaction scores:

| Priority | Mean CSAT |
|---|---:|
| Low | 3.984 |
| Medium | 3.689 |
| High | 3.436 |
| Urgent | 3.115 |

Business interpretation:

Satisfaction distributions differ across every priority pairing.

Urgent tickets have the lowest average satisfaction, indicating an area for further investigation.

## 5. Complexity by Assigned Team

Dunn's test identified significant differences in 14 of the 15 team comparisons.

The only non-significant comparison was:

- Billing vs Tier 2 Support.
- Holm-adjusted p-value: 0.71791593.

Mean complexity:

| Team | Mean Complexity |
|---|---:|
| Engineering | 7.372 |
| Security | 6.882 |
| Billing | 6.116 |
| Tier 2 Support | 6.088 |
| Tier 1 Support | 4.695 |
| AI Assistant | 3.298 |

Business interpretation:

Issue-complexity distributions differ across nearly all assigned-team comparisons.

Billing and Tier 2 Support do not show a statistically significant difference in this comparison.

Team performance should be interpreted in the context of differences in ticket complexity.

## 6. Statistical Interpretation

- Dunn's test was used for pairwise comparisons.
- Holm correction was applied separately within each of the three test families.
- Statistical significance threshold was 0.05.
- Mean ranks were used to understand the direction of distributional differences.
- Displayed zero p-values represent numerical underflow, not literal zero.
- Statistical significance does not establish causation.
- Statistical significance does not automatically establish business importance.

## 7. Limitations

1. The dataset is synthetic.
2. Missing values were excluded.
3. Negative resolution times were excluded.
4. Repeated tickets from the same customers may violate independence assumptions.
5. Dunn's test identifies distributional differences, not causal relationships.
6. Pairwise statistical differences should not be interpreted as proof of operational superiority.
7. Holm correction was applied separately within each analysis family.

## 8. Output Files

- `reports/analysis/eda_posthoc_analysis.txt`

## 9. Conclusion

Post-hoc analysis identified 74 statistically significant pairwise differences out of 76 comparisons.

The findings provide more detailed evidence about differences in resolution-time distributions, satisfaction distributions and issue-complexity distributions.

These results can guide further operational investigation and support future dashboard development.
