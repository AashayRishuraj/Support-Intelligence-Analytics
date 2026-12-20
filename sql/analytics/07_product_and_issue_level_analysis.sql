
-- ============================================================
-- PROJECT: Customer Support Intelligence & Operations
-- FILE: 07_product_and_issue_level_analysis.sql
-- PURPOSE: Product and Issue-Level Analysis
-- ============================================================


-- Q1. Overall ticket volume by product
-- Business question: Which products generate the
-- highest support ticket volume?

SELECT
    p.product_name,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) / SUM(COUNT(*)) OVER (),
        2
    ) AS ticket_percentage
FROM fact_tickets f
JOIN dim_product p
    ON f.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_tickets DESC;


-- Q2. Ticket category distribution by product
-- Business question: What types of support issues
-- are most common for each product?

SELECT
    p.product_name,
    c.category_name,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) /
        SUM(COUNT(*)) OVER (
            PARTITION BY p.product_name
        ),
        2
    ) AS percentage_within_product
FROM fact_tickets f
JOIN dim_product p
    ON f.product_id = p.product_id
JOIN dim_category c
    ON f.category_id = c.category_id
GROUP BY
    p.product_name,
    c.category_name
ORDER BY
    p.product_name,
    total_tickets DESC;


-- Q3. Most frequent issue types
-- Business question: Which specific issue types
-- generate the most support tickets?

SELECT
    issue_type_id,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) / SUM(COUNT(*)) OVER (),
        2
    ) AS ticket_percentage
FROM fact_tickets
WHERE issue_type_id IS NOT NULL
GROUP BY issue_type_id
ORDER BY total_tickets DESC
LIMIT 20;


-- Q4. Resolution time by product
-- Business question: Which products have the highest
-- recorded ticket resolution times?

SELECT
    p.product_name,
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
JOIN dim_product p
    ON f.product_id = p.product_id
WHERE f.resolution_time_hours >= 0
GROUP BY p.product_name
ORDER BY average_resolution_hours DESC;


-- Q5. Customer satisfaction by product
-- Business question: Which products have higher
-- or lower recorded customer satisfaction?

SELECT
    p.product_name,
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
JOIN dim_product p
    ON f.product_id = p.product_id
WHERE f.customer_satisfaction_score BETWEEN 1 AND 5
GROUP BY p.product_name
ORDER BY average_customer_satisfaction DESC;


-- Q6. Escalation rate by product
-- Business question: Which products require human
-- intervention most frequently?

SELECT
    p.product_name,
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
JOIN dim_product p
    ON f.product_id = p.product_id
GROUP BY p.product_name
ORDER BY escalation_percentage DESC;


-- Q7. SLA breach rate by product
-- Business question: Which products have the highest
-- recorded SLA breach percentages?

SELECT
    p.product_name,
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
JOIN dim_product p
    ON f.product_id = p.product_id
GROUP BY p.product_name
ORDER BY recorded_sla_breach_percentage DESC;


-- Q8. Ticket reopening rate by product
-- Business question: Which products have the highest
-- recorded ticket reopening rates?

SELECT
    p.product_name,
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
JOIN dim_product p
    ON f.product_id = p.product_id
GROUP BY p.product_name
ORDER BY reopened_ticket_percentage DESC;


-- Q9. Issue complexity by product
-- Business question: What is the average issue
-- complexity score for each product?

SELECT
    p.product_name,
    COUNT(*) AS total_tickets,
    ROUND(
        AVG(f.issue_complexity_score)::NUMERIC,
        2
    ) AS average_issue_complexity,
    MIN(f.issue_complexity_score) AS minimum_complexity,
    MAX(f.issue_complexity_score) AS maximum_complexity
FROM fact_tickets f
JOIN dim_product p
    ON f.product_id = p.product_id
WHERE f.issue_complexity_score IS NOT NULL
GROUP BY p.product_name
ORDER BY average_issue_complexity DESC;


-- Q10. Top issue types within each product
-- Business question: What are the five most frequent
-- issue types for each product?

WITH product_issue_counts AS (
    SELECT
        p.product_name,
        f.issue_type_id,
        COUNT(*) AS total_tickets
    FROM fact_tickets f
    JOIN dim_product p
        ON f.product_id = p.product_id
    WHERE f.issue_type_id IS NOT NULL
    GROUP BY
        p.product_name,
        f.issue_type_id
),
ranked_issues AS (
    SELECT
        product_name,
        issue_type_id,
        total_tickets,
        ROW_NUMBER() OVER (
            PARTITION BY product_name
            ORDER BY total_tickets DESC, issue_type_id
        ) AS issue_rank
    FROM product_issue_counts
)
SELECT
    product_name,
    issue_type_id,
    total_tickets,
    issue_rank
FROM ranked_issues
WHERE issue_rank <= 5
ORDER BY
    product_name,
    issue_rank;


-- ============================================================
-- END OF GROUP 7
-- ============================================================
