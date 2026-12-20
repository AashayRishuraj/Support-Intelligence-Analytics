
# Agent & Team Performance Analysis

## Project
Customer Support Intelligence & Operations Optimization Platform

## Dataset
- Total tickets: 1,500,000
- Dataset period: January 2022 – December 2024
- Source: Synthetic customer support ticket dataset

## 1. Team Workload Distribution

| Team | Assigned Tickets | Workload Percentage |
|---|---:|---:|
| AI Assistant | 715,653 | 47.71% |
| Tier 2 Support | 225,039 | 15.00% |
| Tier 1 Support | 203,362 | 13.56% |
| Engineering | 141,538 | 9.44% |
| Billing | 131,321 | 8.75% |
| Security | 83,087 | 5.54% |

The AI Assistant accounts for the largest share of assigned tickets.

## 2. Agent Assignment Volume

- AI Assistant has 715,653 assigned tickets.
- Among named human agents, BIL-Aiko I. has the highest assignment count at 33,029.
- Human-agent assignment volumes vary by team and team size.

Ticket assignment volume represents workload, not individual performance.

## 3. Resolved Ticket Volume

- AI Assistant: 642,710 recorded resolved tickets.
- BIL-Cora T.: 29,629.
- BIL-Aiko I.: 29,514.
- BIL-Deva S.: 29,495.
- BIL-Bruno M.: 29,263.

These counts are based on the recorded resolving-agent field.

## 4. Average Resolution Time by Team

| Team | Average Hours | Median Hours |
|---|---:|---:|
| AI Assistant | 1.71 | 0.78 |
| Tier 1 Support | 17.51 | 6.09 |
| Tier 2 Support | 21.78 | 8.66 |
| Engineering | 22.03 | 9.67 |
| Billing | 27.74 | 12.93 |
| Security | 33.56 | 12.64 |

Security and Billing have the highest average resolution times.

These differences may reflect different case complexity and workload composition.

## 5. Resolution Time by Agent

- AI Assistant: 1.71 hours average.
- Human-agent averages range approximately from 17.04 to 33.81 hours.
- The lowest human-agent average in this output is T1-Lena V. at 17.04 hours.
- The highest human-agent average is SEC-Elias R. at 33.81 hours.

Only agents with at least 100 qualifying tickets were included.

These results should not be used as a standalone employee performance ranking.

## 6. Customer Satisfaction by Agent

- AI Assistant: 4.21/5.
- Tier 1 Support agents: approximately 3.27–3.30.
- Tier 2 Support agents: approximately 3.12–3.14.
- Engineering agents: approximately 3.05–3.06.
- Billing agents: approximately 2.99–3.00.
- Security agents: approximately 2.92–2.93.

Only agents with at least 100 valid CSAT records were included.

The AI Assistant has a higher recorded satisfaction score, but ticket complexity and customer mix have not been controlled for.

## 7. Recorded SLA Breach Rate by Team

| Team | Breached Tickets | Breach Percentage |
|---|---:|---:|
| Security | 21,596 | 25.99% |
| Billing | 32,769 | 24.95% |
| Engineering | 26,732 | 18.89% |
| Tier 2 Support | 36,165 | 16.07% |
| Tier 1 Support | 21,710 | 10.68% |
| AI Assistant | 1,151 | 0.16% |

Security and Billing have the highest recorded SLA breach percentages.

The original recorded SLA flag was used.

## 8. Reopened Ticket Percentage by Team

| Team | Reopened Tickets | Reopening Percentage |
|---|---:|---:|
| AI Assistant | 92,162 | 12.88% |
| Engineering | 16,720 | 11.81% |
| Security | 9,050 | 10.89% |
| Billing | 13,341 | 10.16% |
| Tier 2 Support | 22,440 | 9.97% |
| Tier 1 Support | 16,719 | 8.22% |

AI Assistant has the highest recorded reopening percentage.

This should be investigated alongside its high ticket volume and short resolution times.

## 9. Team Workload by Priority

- AI Assistant handles a relatively large Low-priority share: 40.57%.
- Engineering has a 20.82% Urgent-priority share.
- Security has an 18.18% Urgent-priority share.
- Billing has an 18.34% Urgent-priority share.
- Tier 2 Support has a relatively balanced High and Medium distribution.

Team workload composition differs, which is important when comparing team metrics.

## 10. Assigned Versus Resolved Ticket Counts

Assignment and resolution counts are different measures.

A ticket may be assigned to one agent and resolved by another. Therefore, the difference between these counts should not be interpreted as an individual agent's completion rate or backlog.

## Potential Business Recommendations

1. Investigate SLA breaches in Security and Billing.
2. Examine recurring causes of AI Assistant ticket reopening.
3. Review long resolution times in Security and Billing.
4. Investigate whether complex tickets are appropriately routed between Tier 1, Tier 2 and specialist teams.
5. Compare team performance only after accounting for ticket priority and complexity.
6. Separate AI Assistant metrics from human-agent metrics in reporting.
7. Monitor satisfaction and reopening rates together rather than relying only on ticket volume.

## Data Quality and Interpretation Limitations

- The dataset is synthetic.
- AI Assistant is included in the agent dimension alongside human agents.
- Agent workload is not equivalent to agent productivity.
- Assignment and resolution are different activities.
- Ticket complexity and workload mix may affect resolution time.
- The recorded SLA field has previously identified inconsistencies with SLA margin values.
- Customer satisfaction is not available for every ticket.
- Agent comparisons do not establish causation or individual performance quality.

## SQL Validation

- All 10 SQL queries executed successfully.
- No SQL execution errors.
- Agent and team results were returned successfully.
