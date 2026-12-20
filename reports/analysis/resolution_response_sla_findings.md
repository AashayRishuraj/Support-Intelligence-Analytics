
# Resolution, Response Time & SLA Analysis

## Project
Customer Support Intelligence & Operations Optimization Platform

## Dataset
- Total tickets: 1,500,000
- Dataset period: January 2022 – December 2024
- Source: Synthetic customer support ticket dataset

## 1. First Response Time
- Average first response time: 2.98 hours.
- Median first response time: 0.45 hours.
- All 1,500,000 tickets have a recorded non-negative first response time.

The difference between average and median indicates that some tickets have considerably longer response times.

## 2. Resolution Time
- Tickets with non-negative recorded resolution time: 1,345,458.
- Average resolution time: 12.82 hours.
- Median resolution time: 1.84 hours.
- Minimum: 0.05 hours.
- Maximum: 7,160.78 hours.

The average is considerably higher than the median, indicating a right-skewed distribution.

## 3. Resolution Time by Priority
| Priority | Average Hours | Median Hours |
|---|---:|---:|
| Urgent | 8.48 | 2.56 |
| Low | 10.00 | 1.10 |
| High | 14.12 | 3.67 |
| Medium | 15.74 | 2.53 |

Urgent tickets have the lowest average resolution time, while Medium tickets have the highest.

This is an observed association and does not establish that priority caused faster resolution.

## 4. Resolution Time by Category
- Security: 25.76 hours average.
- Refunds: 25.30 hours average.
- Bugs & Errors: 15.54 hours average.
- Account Management: 13.18 hours average.
- Data Sync: 11.84 hours average.
- Billing: 10.44 hours average.
- Subscription: 10.27 hours average.
- Authentication & Access: 8.49 hours average.
- Performance: 8.27 hours average.
- Onboarding & How-To: 7.76 hours average.
- Integrations & API: 6.17 hours average.

Security and Refunds are the two categories with the highest average resolution times.

## 5. Overall Recorded SLA Breach Rate
- No recorded breach: 1,359,877 (90.66%).
- Recorded breach: 140,123 (9.34%).

These results use the original `sla_breached` field.

## 6. SLA Breach by Priority
| Priority | Breached Tickets | Breach Percentage |
|---|---:|---:|
| Urgent | 60,474 | 33.35% |
| High | 51,799 | 13.06% |
| Medium | 26,116 | 5.21% |
| Low | 1,734 | 0.41% |

Urgent tickets have the highest recorded breach percentage.

## 7. SLA Breach by Category
| Category | Breached Tickets | Breach Percentage |
|---|---:|---:|
| Refunds | 26,438 | 21.60% |
| Security | 26,205 | 19.82% |
| Bugs & Errors | 15,281 | 11.81% |
| Data Sync | 14,644 | 10.22% |
| Subscription | 13,640 | 9.54% |
| Billing | 13,340 | 9.33% |
| Account Management | 9,997 | 6.90% |
| Authentication & Access | 8,282 | 6.05% |
| Performance | 6,768 | 5.25% |
| Integrations & API | 3,669 | 2.76% |
| Onboarding & How-To | 1,859 | 1.30% |

Refunds and Security have the highest recorded SLA breach percentages.

## 8. Resolution Time by Support Channel
- Phone: 12.68 hours average.
- Social Media: 12.72 hours average.
- Email: 12.77 hours average.
- Chat: 12.89 hours average.
- Self-Service: 13.01 hours average.

Average resolution times are relatively similar across channels.

## 9. Reopened Ticket Analysis
- Never reopened: 1,329,568 (88.64%).
- Reopened once: 40,273 (2.68%).
- Reopened 2–3 times: 80,121 (5.34%).
- Reopened more than 3 times: 50,038 (3.34%).

A total of 11.36% of tickets have been reopened at least once.

## 10. Customer Satisfaction by Resolution Time
| Resolution Group | Tickets with CSAT | Average CSAT |
|---|---:|---:|
| Under 1 Hour | 399,933 | 4.21 |
| 1–4 Hours | 423,636 | 3.86 |
| 4–24 Hours | 336,722 | 3.16 |
| 1–3 Days | 120,188 | 2.79 |
| Over 3 Days | 63,193 | 2.55 |

Average customer satisfaction decreases across the longer resolution-time groups.

This is a descriptive association and does not establish causation.

## Potential Business Recommendations
1. Investigate the long resolution times in Security and Refunds.
2. Examine the high recorded SLA breach rates for Urgent tickets.
3. Investigate recurring causes of ticket reopening.
4. Review processes associated with tickets taking more than three days to resolve.
5. Explore whether common issues can be resolved through improved self-service resources.
6. Monitor first-response time separately from final resolution time.

## Data Quality and Interpretation Limitations
- Negative resolution times were excluded from resolution-time calculations.
- Missing resolution-time values were excluded from resolution-time calculations.
- The original recorded SLA breach field was used without recalculating it.
- Earlier validation identified inconsistencies between SLA flags and SLA margin values.
- Customer satisfaction is missing for some tickets.
- Resolution-time associations do not prove that faster resolution causes higher satisfaction.
- The dataset is synthetic; findings should not be presented as verified real-world company performance.

## SQL Validation
- All 10 SQL queries executed successfully.
- No SQL execution errors.
