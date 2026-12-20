
-- ============================================================
-- PROJECT: Customer Support Intelligence & Operations
-- FILE: 06_escalation_and_automation_analysis.sql
-- PURPOSE: Escalation and Automation Analysis
-- ============================================================


-- Q1. Overall ticket escalation distribution
-- Business question: What proportion of tickets were
-- escalated to human support?

SELECT
    escalated_to_human,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) / SUM(COUNT(*)) OVER (),
        2
    ) AS ticket_percentage
FROM fact_tickets
GROUP BY escalated_to_human
ORDER BY total_tickets DESC;


-- Q2. Escalation rate by ticket priority
-- Business question: Which priority levels have the
-- highest human escalation rates?

SELECT
    p.priority_name,
    COUNT(*) AS total_tickets,
    COUNT(*) FILTER (
        WHERE f.escalated_to_human = 'Yes'
    ) AS escalated_tickets,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE f.escalated_to_human = 'Yes'
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS escalation_percentage
FROM fact_tickets f
JOIN dim_priority p
    ON f.priority_id = p.priority_id
GROUP BY p.priority_name
ORDER BY escalation_percentage DESC;


-- Q3. Escalation rate by ticket category
-- Business question: Which support categories require
-- human intervention most frequently?

SELECT
    c.category_name,
    COUNT(*) AS total_tickets,
    COUNT(*) FILTER (
        WHERE f.escalated_to_human = 'Yes'
    ) AS escalated_tickets,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE f.escalated_to_human = 'Yes'
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS escalation_percentage
FROM fact_tickets f
JOIN dim_category c
    ON f.category_id = c.category_id
GROUP BY c.category_name
ORDER BY escalation_percentage DESC;


-- Q4. Ticket distribution by automation status
-- Business question: How many tickets were automatically
-- resolved versus not automatically resolved?

SELECT
    auto_resolved,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) / SUM(COUNT(*)) OVER (),
        2
    ) AS ticket_percentage
FROM fact_tickets
GROUP BY auto_resolved
ORDER BY total_tickets DESC;


-- Q5. AI automation rate by ticket category
-- Business question: Which categories have the highest
-- recorded automatic resolution rates?

SELECT
    c.category_name,
    COUNT(*) AS total_tickets,
    COUNT(*) FILTER (
        WHERE f.auto_resolved = 'Yes'
    ) AS automatically_resolved_tickets,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE f.auto_resolved = 'Yes'
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS automation_percentage
FROM fact_tickets f
JOIN dim_category c
    ON f.category_id = c.category_id
GROUP BY c.category_name
ORDER BY automation_percentage DESC;


-- Q6. Escalation reasons
-- Business question: What are the most frequently
-- recorded reasons for escalation?

SELECT
    escalation_reason,
    COUNT(*) AS total_escalated_tickets,
    ROUND(
        100.0 * COUNT(*) /
        SUM(COUNT(*)) OVER (),
        2
    ) AS percentage_of_escalations
FROM fact_tickets
WHERE escalated_to_human = 'Yes'
  AND escalation_reason IS NOT NULL
GROUP BY escalation_reason
ORDER BY total_escalated_tickets DESC;


-- Q7. Resolution time by escalation status
-- Business question: How does recorded resolution time
-- differ between escalated and non-escalated tickets?

SELECT
    escalated_to_human,
    COUNT(resolution_time_hours) AS tickets_with_resolution_time,
    ROUND(
        AVG(resolution_time_hours)::NUMERIC,
        2
    ) AS average_resolution_hours,
    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (
            ORDER BY resolution_time_hours
        )::NUMERIC,
        2
    ) AS median_resolution_hours
FROM fact_tickets
WHERE resolution_time_hours >= 0
GROUP BY escalated_to_human
ORDER BY average_resolution_hours;


-- Q8. Customer satisfaction by escalation status
-- Business question: Does recorded customer satisfaction
-- differ between escalated and non-escalated tickets?

SELECT
    escalated_to_human,
    COUNT(customer_satisfaction_score) AS tickets_with_csat,
    ROUND(
        AVG(customer_satisfaction_score)::NUMERIC,
        2
    ) AS average_customer_satisfaction,
    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (
            ORDER BY customer_satisfaction_score
        )::NUMERIC,
        2
    ) AS median_customer_satisfaction
FROM fact_tickets
WHERE customer_satisfaction_score BETWEEN 1 AND 5
GROUP BY escalated_to_human
ORDER BY average_customer_satisfaction DESC;


-- Q9. Escalation rate by issue complexity
-- Business question: Are more complex tickets escalated
-- to human support more frequently?

SELECT
    issue_complexity_score,
    COUNT(*) AS total_tickets,
    COUNT(*) FILTER (
        WHERE escalated_to_human = 'Yes'
    ) AS escalated_tickets,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE escalated_to_human = 'Yes'
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS escalation_percentage
FROM fact_tickets
GROUP BY issue_complexity_score
ORDER BY issue_complexity_score;


-- Q10. SLA breach rate by automation status
-- Business question: How does the recorded SLA breach
-- percentage differ by automatic resolution status?

SELECT
    auto_resolved,
    COUNT(*) AS total_tickets,
    COUNT(*) FILTER (
        WHERE sla_breached = 'Yes'
    ) AS breached_tickets,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE sla_breached = 'Yes'
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS recorded_sla_breach_percentage
FROM fact_tickets
GROUP BY auto_resolved
ORDER BY recorded_sla_breach_percentage DESC;


-- ============================================================
-- END OF GROUP 6
-- ============================================================
