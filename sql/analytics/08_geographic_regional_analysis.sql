
-- ============================================================
-- PROJECT: Customer Support Intelligence & Operations
-- FILE: 08_geographic_regional_analysis.sql
-- PURPOSE: Geographic and Regional Analysis
-- ============================================================


-- Q1. Overall ticket volume by region
-- Business question: Which regions generate the highest
-- support ticket volume?

SELECT
    r.region_name,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) / SUM(COUNT(*)) OVER (),
        2
    ) AS ticket_percentage
FROM fact_tickets f
JOIN dim_region r
    ON f.region_id = r.region_id
GROUP BY r.region_name
ORDER BY total_tickets DESC;


-- Q2. Ticket category distribution by region
-- Business question: What are the most common support
-- categories in each region?

SELECT
    r.region_name,
    c.category_name,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) /
        SUM(COUNT(*)) OVER (
            PARTITION BY r.region_name
        ),
        2
    ) AS percentage_within_region
FROM fact_tickets f
JOIN dim_region r
    ON f.region_id = r.region_id
JOIN dim_category c
    ON f.category_id = c.category_id
GROUP BY
    r.region_name,
    c.category_name
ORDER BY
    r.region_name,
    total_tickets DESC;


-- Q3. Priority distribution by region
-- Business question: How does ticket priority composition
-- differ across regions?

SELECT
    r.region_name,
    p.priority_name,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) /
        SUM(COUNT(*)) OVER (
            PARTITION BY r.region_name
        ),
        2
    ) AS percentage_within_region
FROM fact_tickets f
JOIN dim_region r
    ON f.region_id = r.region_id
JOIN dim_priority p
    ON f.priority_id = p.priority_id
GROUP BY
    r.region_name,
    p.priority_name
ORDER BY
    r.region_name,
    total_tickets DESC;


-- Q4. Average and median resolution time by region
-- Business question: Which regions have the highest
-- recorded resolution times?

SELECT
    r.region_name,
    COUNT(f.resolution_time_hours) AS tickets_with_resolution_time,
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
JOIN dim_region r
    ON f.region_id = r.region_id
WHERE f.resolution_time_hours >= 0
GROUP BY r.region_name
ORDER BY average_resolution_hours DESC;


-- Q5. Customer satisfaction by region
-- Business question: Which regions have higher or lower
-- recorded customer satisfaction?

SELECT
    r.region_name,
    COUNT(f.customer_satisfaction_score) AS tickets_with_csat,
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
JOIN dim_region r
    ON f.region_id = r.region_id
WHERE f.customer_satisfaction_score BETWEEN 1 AND 5
GROUP BY r.region_name
ORDER BY average_customer_satisfaction DESC;


-- Q6. Escalation rate by region
-- Business question: Which regions have the highest
-- recorded human escalation rates?

SELECT
    r.region_name,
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
JOIN dim_region r
    ON f.region_id = r.region_id
GROUP BY r.region_name
ORDER BY escalation_percentage DESC;


-- Q7. Recorded SLA breach rate by region
-- Business question: Which regions have the highest
-- recorded SLA breach percentages?

SELECT
    r.region_name,
    COUNT(*) AS total_tickets,
    COUNT(*) FILTER (
        WHERE f.sla_breached = 'Yes'
    ) AS breached_tickets,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE f.sla_breached = 'Yes'
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS recorded_sla_breach_percentage
FROM fact_tickets f
JOIN dim_region r
    ON f.region_id = r.region_id
GROUP BY r.region_name
ORDER BY recorded_sla_breach_percentage DESC;


-- Q8. Support channel distribution by region
-- Business question: Which support channels are most
-- frequently used in each region?

SELECT
    r.region_name,
    ch.channel_name,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) /
        SUM(COUNT(*)) OVER (
            PARTITION BY r.region_name
        ),
        2
    ) AS percentage_within_region
FROM fact_tickets f
JOIN dim_region r
    ON f.region_id = r.region_id
JOIN dim_channel ch
    ON f.channel_id = ch.channel_id
GROUP BY
    r.region_name,
    ch.channel_name
ORDER BY
    r.region_name,
    total_tickets DESC;


-- Q9. Product ticket distribution by region
-- Business question: Which products generate the most
-- support tickets in each region?

SELECT
    r.region_name,
    p.product_name,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) /
        SUM(COUNT(*)) OVER (
            PARTITION BY r.region_name
        ),
        2
    ) AS percentage_within_region
FROM fact_tickets f
JOIN dim_region r
    ON f.region_id = r.region_id
JOIN dim_product p
    ON f.product_id = p.product_id
GROUP BY
    r.region_name,
    p.product_name
ORDER BY
    r.region_name,
    total_tickets DESC;


-- Q10. Average issue complexity by region
-- Business question: Which regions have the highest
-- average recorded issue complexity?

SELECT
    r.region_name,
    COUNT(*) AS total_tickets,
    ROUND(
        AVG(f.issue_complexity_score)::NUMERIC,
        2
    ) AS average_issue_complexity,
    MIN(f.issue_complexity_score) AS minimum_complexity,
    MAX(f.issue_complexity_score) AS maximum_complexity
FROM fact_tickets f
JOIN dim_region r
    ON f.region_id = r.region_id
WHERE f.issue_complexity_score IS NOT NULL
GROUP BY r.region_name
ORDER BY average_issue_complexity DESC;


-- ============================================================
-- END OF GROUP 8
-- ============================================================
