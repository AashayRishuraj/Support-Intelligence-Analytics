
-- ============================================================
-- PROJECT: Customer Support Intelligence & Operations
-- FILE: 03_resolution_response_sla_analysis.sql
-- PURPOSE: Resolution, Response Time and SLA Analysis
-- ============================================================


-- Q1. Overall first response time
-- Business question: How quickly does support respond initially?

SELECT
    COUNT(*) AS total_tickets,
    COUNT(first_response_time_hours) AS tickets_with_response_time,
    ROUND(AVG(first_response_time_hours)::NUMERIC, 2)
        AS average_response_hours,
    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (ORDER BY first_response_time_hours)::NUMERIC,
        2
    ) AS median_response_hours
FROM fact_tickets
WHERE first_response_time_hours >= 0;


-- Q2. Overall resolution time
-- Business question: How long do tickets take to resolve?

SELECT
    COUNT(*) AS tickets_with_resolution_time,
    ROUND(AVG(resolution_time_hours)::NUMERIC, 2)
        AS average_resolution_hours,
    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (ORDER BY resolution_time_hours)::NUMERIC,
        2
    ) AS median_resolution_hours,
    ROUND(MIN(resolution_time_hours)::NUMERIC, 2)
        AS minimum_resolution_hours,
    ROUND(MAX(resolution_time_hours)::NUMERIC, 2)
        AS maximum_resolution_hours
FROM fact_tickets
WHERE resolution_time_hours >= 0;


-- Q3. Resolution time by priority
-- Business question: Does resolution time differ by priority?

SELECT
    p.priority_name,
    COUNT(*) AS tickets_with_resolution_time,
    ROUND(AVG(f.resolution_time_hours)::NUMERIC, 2)
        AS average_resolution_hours,
    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (ORDER BY f.resolution_time_hours)::NUMERIC,
        2
    ) AS median_resolution_hours
FROM fact_tickets f
JOIN dim_priority p
    ON f.priority_id = p.priority_id
WHERE f.resolution_time_hours >= 0
GROUP BY p.priority_name
ORDER BY average_resolution_hours;


-- Q4. Resolution time by category
-- Business question: Which categories take longer to resolve?

SELECT
    c.category_name,
    COUNT(*) AS tickets_with_resolution_time,
    ROUND(AVG(f.resolution_time_hours)::NUMERIC, 2)
        AS average_resolution_hours,
    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (ORDER BY f.resolution_time_hours)::NUMERIC,
        2
    ) AS median_resolution_hours
FROM fact_tickets f
JOIN dim_category c
    ON f.category_id = c.category_id
WHERE f.resolution_time_hours >= 0
GROUP BY c.category_name
ORDER BY average_resolution_hours DESC;


-- Q5. Overall recorded SLA breach distribution
-- Business question: How many tickets are marked as SLA breached?

SELECT
    sla_breached,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) / SUM(COUNT(*)) OVER (),
        2
    ) AS percentage_of_tickets
FROM fact_tickets
GROUP BY sla_breached
ORDER BY total_tickets DESC;


-- Q6. SLA breach distribution by priority
-- Business question: Which priorities have the most recorded breaches?

SELECT
    p.priority_name,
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
JOIN dim_priority p
    ON f.priority_id = p.priority_id
GROUP BY p.priority_name
ORDER BY recorded_breach_percentage DESC;


-- Q7. SLA breach distribution by category
-- Business question: Which categories have the highest
-- recorded SLA breach percentage?

SELECT
    c.category_name,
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
JOIN dim_category c
    ON f.category_id = c.category_id
GROUP BY c.category_name
ORDER BY recorded_breach_percentage DESC;


-- Q8. Resolution time by support channel
-- Business question: Does resolution time vary by channel?

SELECT
    ch.channel_name,
    COUNT(*) AS tickets_with_resolution_time,
    ROUND(AVG(f.resolution_time_hours)::NUMERIC, 2)
        AS average_resolution_hours,
    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (ORDER BY f.resolution_time_hours)::NUMERIC,
        2
    ) AS median_resolution_hours
FROM fact_tickets f
JOIN dim_channel ch
    ON f.channel_id = ch.channel_id
WHERE f.resolution_time_hours >= 0
GROUP BY ch.channel_name
ORDER BY average_resolution_hours;


-- Q9. Reopened ticket analysis
-- Business question: How frequently are tickets reopened?

SELECT
    CASE
        WHEN reopen_count = 0 THEN 'Never Reopened'
        WHEN reopen_count = 1 THEN 'Reopened Once'
        WHEN reopen_count BETWEEN 2 AND 3 THEN 'Reopened 2-3 Times'
        ELSE 'Reopened More Than 3 Times'
    END AS reopen_category,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) / SUM(COUNT(*)) OVER (),
        2
    ) AS percentage_of_tickets
FROM fact_tickets
GROUP BY
    CASE
        WHEN reopen_count = 0 THEN 'Never Reopened'
        WHEN reopen_count = 1 THEN 'Reopened Once'
        WHEN reopen_count BETWEEN 2 AND 3 THEN 'Reopened 2-3 Times'
        ELSE 'Reopened More Than 3 Times'
    END
ORDER BY total_tickets DESC;


-- Q10. Customer satisfaction by resolution time
-- Business question: How does recorded customer satisfaction
-- vary across resolution-time groups?
-- This is descriptive analysis, not proof of causation.

WITH resolution_groups AS (
    SELECT
        CASE
            WHEN resolution_time_hours < 1
                THEN 'Under 1 Hour'
            WHEN resolution_time_hours < 4
                THEN '1-4 Hours'
            WHEN resolution_time_hours < 24
                THEN '4-24 Hours'
            WHEN resolution_time_hours < 72
                THEN '1-3 Days'
            ELSE 'Over 3 Days'
        END AS resolution_group,
        customer_satisfaction_score
    FROM fact_tickets
    WHERE resolution_time_hours >= 0
      AND customer_satisfaction_score BETWEEN 1 AND 5
)
SELECT
    resolution_group,
    COUNT(*) AS tickets_with_csat,
    ROUND(AVG(customer_satisfaction_score)::NUMERIC, 2)
        AS average_customer_satisfaction,
    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (
            ORDER BY customer_satisfaction_score
        )::NUMERIC,
        2
    ) AS median_customer_satisfaction
FROM resolution_groups
GROUP BY resolution_group
ORDER BY
    CASE resolution_group
        WHEN 'Under 1 Hour' THEN 1
        WHEN '1-4 Hours' THEN 2
        WHEN '4-24 Hours' THEN 3
        WHEN '1-3 Days' THEN 4
        ELSE 5
    END;


-- ============================================================
-- END OF GROUP 3
-- ============================================================
