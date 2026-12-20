
-- ============================================================
-- PROJECT: Customer Support Intelligence & Operations
-- FILE: 04_agent_team_performance_analysis.sql
-- PURPOSE: Agent and Team Performance Analysis
-- ============================================================


-- Q1. Ticket volume by assigned team
-- Business question: How is ticket workload distributed
-- across support teams?

SELECT
    t.team_name,
    COUNT(*) AS assigned_tickets,
    ROUND(
        100.0 * COUNT(*) / SUM(COUNT(*)) OVER (),
        2
    ) AS workload_percentage
FROM fact_tickets f
JOIN dim_team t
    ON f.team_id = t.team_id
GROUP BY t.team_name
ORDER BY assigned_tickets DESC;


-- Q2. Ticket assignment volume by agent
-- Business question: How many tickets are assigned to
-- each support agent?

SELECT
    a.agent_name,
    COUNT(*) AS assigned_tickets
FROM fact_tickets f
JOIN dim_agent a
    ON f.assigned_agent_id = a.agent_id
GROUP BY a.agent_name
ORDER BY assigned_tickets DESC;


-- Q3. Resolved ticket volume by agent
-- Business question: How many tickets have a recorded
-- resolving agent?

SELECT
    a.agent_name,
    COUNT(*) AS resolved_tickets
FROM fact_tickets f
JOIN dim_agent a
    ON f.resolved_agent_id = a.agent_id
GROUP BY a.agent_name
ORDER BY resolved_tickets DESC;


-- Q4. Average resolution time by assigned team
-- Business question: How does recorded resolution time
-- vary across support teams?

SELECT
    t.team_name,
    COUNT(*) AS tickets_with_resolution_time,
    ROUND(
        AVG(f.resolution_time_hours)::NUMERIC,
        2
    ) AS average_resolution_hours,
    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (
            ORDER BY f.resolution_time_hours
        )::NUMERIC,
        2
    ) AS median_resolution_hours
FROM fact_tickets f
JOIN dim_team t
    ON f.team_id = t.team_id
WHERE f.resolution_time_hours >= 0
GROUP BY t.team_name
ORDER BY average_resolution_hours;


-- Q5. Resolution time by resolving agent
-- Business question: What are the recorded resolution
-- time patterns for agents with resolved tickets?
-- Minimum sample size: 100 tickets.

SELECT
    a.agent_name,
    COUNT(*) AS tickets_with_resolution_time,
    ROUND(
        AVG(f.resolution_time_hours)::NUMERIC,
        2
    ) AS average_resolution_hours,
    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (
            ORDER BY f.resolution_time_hours
        )::NUMERIC,
        2
    ) AS median_resolution_hours
FROM fact_tickets f
JOIN dim_agent a
    ON f.resolved_agent_id = a.agent_id
WHERE f.resolution_time_hours >= 0
GROUP BY a.agent_name
HAVING COUNT(*) >= 100
ORDER BY average_resolution_hours;


-- Q6. Customer satisfaction by resolving agent
-- Business question: What satisfaction scores are recorded
-- for tickets resolved by each agent?
-- Minimum sample size: 100 valid CSAT records.

SELECT
    a.agent_name,
    COUNT(*) AS tickets_with_csat,
    ROUND(
        AVG(f.customer_satisfaction_score)::NUMERIC,
        2
    ) AS average_customer_satisfaction,
    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (
            ORDER BY f.customer_satisfaction_score
        )::NUMERIC,
        2
    ) AS median_customer_satisfaction
FROM fact_tickets f
JOIN dim_agent a
    ON f.resolved_agent_id = a.agent_id
WHERE f.customer_satisfaction_score BETWEEN 1 AND 5
GROUP BY a.agent_name
HAVING COUNT(*) >= 100
ORDER BY average_customer_satisfaction DESC;


-- Q7. Recorded SLA breach rate by assigned team
-- Business question: Which teams have the highest
-- recorded SLA breach percentages?

SELECT
    t.team_name,
    COUNT(*) AS total_tickets,
    COUNT(*) FILTER (
        WHERE f.sla_breached = 'Yes'
    ) AS breached_tickets,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE f.sla_breached = 'Yes'
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS recorded_breach_percentage
FROM fact_tickets f
JOIN dim_team t
    ON f.team_id = t.team_id
GROUP BY t.team_name
ORDER BY recorded_breach_percentage DESC;


-- Q8. Reopened ticket percentage by assigned team
-- Business question: Which teams have the highest
-- proportion of tickets reopened at least once?

SELECT
    t.team_name,
    COUNT(*) AS total_tickets,
    COUNT(*) FILTER (
        WHERE f.reopen_count > 0
    ) AS reopened_tickets,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE f.reopen_count > 0
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS reopened_ticket_percentage
FROM fact_tickets f
JOIN dim_team t
    ON f.team_id = t.team_id
GROUP BY t.team_name
ORDER BY reopened_ticket_percentage DESC;


-- Q9. Team workload by priority
-- Business question: What priority mix does each team handle?

SELECT
    t.team_name,
    p.priority_name,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) /
        SUM(COUNT(*)) OVER (
            PARTITION BY t.team_name
        ),
        2
    ) AS percentage_within_team
FROM fact_tickets f
JOIN dim_team t
    ON f.team_id = t.team_id
JOIN dim_priority p
    ON f.priority_id = p.priority_id
GROUP BY
    t.team_name,
    p.priority_name
ORDER BY
    t.team_name,
    total_tickets DESC;


-- Q10. Assigned versus resolved ticket volume by agent
-- Business question: How do assignment counts compare with
-- recorded resolving-agent counts?
-- These are different roles and are not necessarily
-- expected to match.

WITH assigned AS (
    SELECT
        assigned_agent_id AS agent_id,
        COUNT(*) AS assigned_tickets
    FROM fact_tickets
    WHERE assigned_agent_id IS NOT NULL
    GROUP BY assigned_agent_id
),
resolved AS (
    SELECT
        resolved_agent_id AS agent_id,
        COUNT(*) AS resolved_tickets
    FROM fact_tickets
    WHERE resolved_agent_id IS NOT NULL
    GROUP BY resolved_agent_id
)
SELECT
    a.agent_name,
    COALESCE(ass.assigned_tickets, 0) AS assigned_tickets,
    COALESCE(res.resolved_tickets, 0) AS resolved_tickets
FROM dim_agent a
LEFT JOIN assigned ass
    ON a.agent_id = ass.agent_id
LEFT JOIN resolved res
    ON a.agent_id = res.agent_id
ORDER BY assigned_tickets DESC;


-- ============================================================
-- END OF GROUP 4
-- ============================================================
