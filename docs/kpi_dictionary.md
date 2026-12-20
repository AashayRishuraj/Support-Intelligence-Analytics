
# Customer Support Intelligence & Operations Optimization Platform
# Business KPI Dictionary

## 1. Purpose

This document defines the business KPIs used throughout the project.

All KPI calculations must follow these definitions to maintain consistency between PostgreSQL, Python and Power BI.

Dataset: Synthetic Customer Support Ticket Dataset.

Total source records: 1,500,000.

## 2. Ticket Volume KPIs

### KPI 1: Total Tickets

Definition: Total number of unique support tickets.

Calculation:
COUNT(DISTINCT ticket_id)

Source:
fact_tickets.ticket_id

Format: Whole number.

### KPI 2: Daily Ticket Volume

Definition: Number of tickets created on each calendar date.

Calculation:
COUNT(DISTINCT ticket_id), grouped by DATE(created_at).

Source:
fact_tickets.created_at

Format: Whole number.

### KPI 3: Monthly Ticket Volume

Definition: Number of tickets created in each calendar month.

Calculation:
COUNT(DISTINCT ticket_id), grouped by year and month of created_at.

Source:
fact_tickets.created_at

Format: Whole number.

### KPI 4: Month-over-Month Ticket Growth

Definition: Percentage change in ticket volume compared with the previous month.

Calculation:

(Current Month Tickets - Previous Month Tickets)
/
Previous Month Tickets * 100

Source:
Monthly ticket volume.

Format: Percentage.

## 3. Response and Resolution KPIs

### KPI 5: Average First Response Time

Definition: Average time taken to provide the first response to a ticket.

Calculation:
AVERAGE(first_response_time_hours)

Source:
fact_tickets.first_response_time_hours

Format: Hours.

### KPI 6: Median First Response Time

Definition: Median time taken to provide the first response.

Calculation:
MEDIAN(first_response_time_hours)

Source:
fact_tickets.first_response_time_hours

Format: Hours.

### KPI 7: Average Resolution Time

Definition: Average recorded resolution duration for tickets with valid, non-negative resolution time.

Calculation:
AVERAGE(resolution_time_hours)
after excluding missing and negative values.

Source:
fact_tickets.resolution_time_hours

Format: Hours.

### KPI 8: Median Resolution Time

Definition: Median recorded resolution duration for tickets with valid, non-negative resolution time.

Calculation:
MEDIAN(resolution_time_hours)
after excluding missing and negative values.

Source:
fact_tickets.resolution_time_hours

Format: Hours.

## 4. SLA KPIs

### KPI 9: SLA Breach Rate

Definition: Percentage of tickets with a recorded SLA status that breached the SLA.

Calculation:

Count of tickets where sla_breached = 'Yes'
/
Count of tickets where sla_breached is 'Yes' or 'No'
* 100

Source:
fact_tickets.sla_breached

Important:
Missing SLA status must not be counted as a non-breach.

Format: Percentage.

### KPI 10: SLA Breach Ticket Count

Definition: Number of tickets with a recorded SLA breach.

Calculation:
COUNT(ticket_id) WHERE sla_breached = 'Yes'

Source:
fact_tickets.sla_breached

Format: Whole number.

## 5. Customer Satisfaction KPIs

### KPI 11: Average Customer Satisfaction

Definition: Average customer satisfaction score across tickets with a recorded score.

Calculation:
AVERAGE(customer_satisfaction_score)

Source:
fact_tickets.customer_satisfaction_score

Format: Decimal score out of 5.

### KPI 12: Satisfaction Response Coverage

Definition: Percentage of all tickets with a recorded customer satisfaction score.

Calculation:

Count of tickets with non-null customer_satisfaction_score
/
Total ticket count
* 100

Source:
fact_tickets.customer_satisfaction_score

Format: Percentage.

## 6. Escalation KPIs

### KPI 13: Escalation Rate

Definition: Percentage of tickets with a known escalation status that were escalated to a human.

Calculation:

Count where escalated_to_human = 'Yes'
/
Count where escalated_to_human is 'Yes' or 'No'
* 100

Source:
fact_tickets.escalated_to_human

Important:
Missing escalation status must be excluded from the denominator.

Format: Percentage.

### KPI 14: Escalated Ticket Count

Definition: Number of tickets recorded as escalated to a human.

Calculation:
COUNT(ticket_id) WHERE escalated_to_human = 'Yes'

Source:
fact_tickets.escalated_to_human

Format: Whole number.

## 7. Automation KPIs

### KPI 15: Automation Rate

Definition: Percentage of tickets with a known automation status that were automatically resolved.

Calculation:

Count where auto_resolved = 'Yes'
/
Count where auto_resolved is 'Yes' or 'No'
* 100

Source:
fact_tickets.auto_resolved

Important:
Missing automation status must be excluded from the denominator.

Format: Percentage.

### KPI 16: Automatically Resolved Ticket Count

Definition: Number of tickets recorded as automatically resolved.

Calculation:
COUNT(ticket_id) WHERE auto_resolved = 'Yes'

Source:
fact_tickets.auto_resolved

Format: Whole number.

## 8. Reopening KPIs

### KPI 17: Reopened Ticket Rate

Definition: Percentage of tickets with at least one recorded reopening.

Calculation:

Count where reopen_count > 0
/
Total ticket count
* 100

Source:
fact_tickets.reopen_count

Format: Percentage.

### KPI 18: Average Reopen Count

Definition: Average number of recorded reopenings per ticket.

Calculation:
AVERAGE(reopen_count)

Source:
fact_tickets.reopen_count

Format: Decimal.

## 9. Complexity KPIs

### KPI 19: Average Issue Complexity

Definition: Average recorded issue complexity score.

Calculation:
AVERAGE(issue_complexity_score)

Source:
fact_tickets.issue_complexity_score

Scale: 1–10.

Format: Decimal.

### KPI 20: High-Complexity Ticket Count

Definition: Number of tickets with an issue complexity score of 8 or higher.

Calculation:
COUNT(ticket_id) WHERE issue_complexity_score >= 8

Source:
fact_tickets.issue_complexity_score

Format: Whole number.

## 10. Reporting and Calculation Rules

1. Ticket-level calculations must use ticket_id as the unique ticket identifier.
2. Missing values must be handled explicitly.
3. Missing SLA, escalation and automation statuses must not be treated as negative outcomes.
4. Negative resolution durations must be excluded from valid resolution-time calculations.
5. Average and median resolution time should both be reported because the duration distribution is highly skewed.
6. Time-based analysis should use created_at unless another timestamp is explicitly specified.
7. SLA breach calculations must use the recorded sla_breached field rather than silently deriving a replacement from sla_breach_margin.
8. Customer-level unique counts must not be calculated using unverified customer identifiers.
9. Agent productivity must not be inferred from ticket counts alone.
10. The dataset is synthetic, and dashboard findings must disclose this limitation.

## 11. KPI Governance

All KPIs should be validated against PostgreSQL results before implementation in Power BI.

Any changes to definitions must be documented here and applied consistently across the project.
