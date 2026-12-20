
-- ============================================================
-- PROJECT: Customer Support Intelligence & Operations
-- FILE: 05_customer_behaviour_segmentation_analysis.sql
-- PURPOSE: Customer Behaviour and Segmentation Analysis
-- ============================================================


-- Q1. Ticket volume by customer segment
-- Business question: Which customer segments generate
-- the highest support ticket volume?

SELECT
    cs.segment_name,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) / SUM(COUNT(*)) OVER (),
        2
    ) AS ticket_percentage
FROM fact_tickets f
JOIN dim_customer_segment cs
    ON f.segment_id = cs.segment_id
GROUP BY cs.segment_name
ORDER BY total_tickets DESC;


-- Q2. Ticket volume by customer tenure group
-- Business question: How does support demand vary
-- across customer tenure groups?

WITH tenure_groups AS (
    SELECT
        CASE
            WHEN customer_tenure_months < 6
                THEN '0-5 Months'
            WHEN customer_tenure_months < 12
                THEN '6-11 Months'
            WHEN customer_tenure_months < 24
                THEN '12-23 Months'
            WHEN customer_tenure_months < 36
                THEN '24-35 Months'
            ELSE '36+ Months'
        END AS tenure_group,
        customer_tenure_months
    FROM fact_tickets
)
SELECT
    tenure_group,
    COUNT(*) AS total_tickets,
    ROUND(
        AVG(customer_tenure_months)::NUMERIC,
        2
    ) AS average_tenure_months
FROM tenure_groups
GROUP BY tenure_group
ORDER BY
    CASE tenure_group
        WHEN '0-5 Months' THEN 1
        WHEN '6-11 Months' THEN 2
        WHEN '12-23 Months' THEN 3
        WHEN '24-35 Months' THEN 4
        ELSE 5
    END;


-- Q3. Historical customer ticket activity
-- Business question: How many previous tickets had
-- customers recorded before the current ticket?
--
-- Note: previous_tickets is a source-provided historical
-- attribute, not a distinct-customer identifier.

WITH ticket_groups AS (
    SELECT
        CASE
            WHEN previous_tickets = 0
                THEN 'No Previous Tickets'
            WHEN previous_tickets = 1
                THEN '1 Previous Ticket'
            WHEN previous_tickets BETWEEN 2 AND 5
                THEN '2-5 Previous Tickets'
            WHEN previous_tickets BETWEEN 6 AND 10
                THEN '6-10 Previous Tickets'
            ELSE 'More Than 10 Previous Tickets'
        END AS previous_ticket_group,
        CASE
            WHEN previous_tickets = 0 THEN 1
            WHEN previous_tickets = 1 THEN 2
            WHEN previous_tickets BETWEEN 2 AND 5 THEN 3
            WHEN previous_tickets BETWEEN 6 AND 10 THEN 4
            ELSE 5
        END AS sort_order,
        previous_tickets
    FROM fact_tickets
)
SELECT
    previous_ticket_group,
    COUNT(*) AS current_ticket_records,
    ROUND(
        AVG(previous_tickets)::NUMERIC,
        2
    ) AS average_previous_tickets
FROM ticket_groups
GROUP BY
    previous_ticket_group,
    sort_order
ORDER BY sort_order;


-- Q4. Ticket distribution by customer age group
-- Business question: How is support demand distributed
-- across customer age groups?

WITH age_groups AS (
    SELECT
        CASE
            WHEN customer_age < 25
                THEN 'Under 25'
            WHEN customer_age BETWEEN 25 AND 34
                THEN '25-34'
            WHEN customer_age BETWEEN 35 AND 44
                THEN '35-44'
            WHEN customer_age BETWEEN 45 AND 54
                THEN '45-54'
            ELSE '55 and Above'
        END AS age_group
    FROM fact_tickets
    WHERE customer_age IS NOT NULL
)
SELECT
    age_group,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) / SUM(COUNT(*)) OVER (),
        2
    ) AS ticket_percentage
FROM age_groups
GROUP BY age_group
ORDER BY
    CASE age_group
        WHEN 'Under 25' THEN 1
        WHEN '25-34' THEN 2
        WHEN '35-44' THEN 3
        WHEN '45-54' THEN 4
        ELSE 5
    END;


-- Q5. Customer satisfaction by customer segment
-- Business question: Which customer segments report
-- higher or lower satisfaction?

SELECT
    cs.segment_name,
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
JOIN dim_customer_segment cs
    ON f.segment_id = cs.segment_id
WHERE f.customer_satisfaction_score BETWEEN 1 AND 5
GROUP BY cs.segment_name
ORDER BY average_customer_satisfaction DESC;


-- Q6. Customer satisfaction by subscription type
-- Business question: Does recorded satisfaction vary
-- across subscription types?

SELECT
    s.subscription_type,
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
JOIN dim_subscription s
    ON f.subscription_id = s.subscription_id
WHERE f.customer_satisfaction_score BETWEEN 1 AND 5
GROUP BY s.subscription_type
ORDER BY average_customer_satisfaction DESC;


-- Q7. Reopened ticket percentage by customer segment
-- Business question: Which segments have the highest
-- recorded ticket reopening rates?

SELECT
    cs.segment_name,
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
JOIN dim_customer_segment cs
    ON f.segment_id = cs.segment_id
GROUP BY cs.segment_name
ORDER BY reopened_ticket_percentage DESC;


-- Q8. Priority distribution by customer segment
-- Business question: What priority mix is observed
-- across customer segments?

SELECT
    cs.segment_name,
    p.priority_name,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) /
        SUM(COUNT(*)) OVER (
            PARTITION BY cs.segment_name
        ),
        2
    ) AS percentage_within_segment
FROM fact_tickets f
JOIN dim_customer_segment cs
    ON f.segment_id = cs.segment_id
JOIN dim_priority p
    ON f.priority_id = p.priority_id
GROUP BY
    cs.segment_name,
    p.priority_name
ORDER BY
    cs.segment_name,
    total_tickets DESC;


-- Q9. Resolution time by customer tenure group
-- Business question: Does recorded resolution time
-- vary across customer tenure groups?

WITH tenure_groups AS (
    SELECT
        CASE
            WHEN customer_tenure_months < 6
                THEN '0-5 Months'
            WHEN customer_tenure_months < 12
                THEN '6-11 Months'
            WHEN customer_tenure_months < 24
                THEN '12-23 Months'
            WHEN customer_tenure_months < 36
                THEN '24-35 Months'
            ELSE '36+ Months'
        END AS tenure_group,
        resolution_time_hours
    FROM fact_tickets
    WHERE resolution_time_hours >= 0
)
SELECT
    tenure_group,
    COUNT(*) AS tickets_with_resolution_time,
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
FROM tenure_groups
GROUP BY tenure_group
ORDER BY
    CASE tenure_group
        WHEN '0-5 Months' THEN 1
        WHEN '6-11 Months' THEN 2
        WHEN '12-23 Months' THEN 3
        WHEN '24-35 Months' THEN 4
        ELSE 5
    END;


-- Q10. Recorded SLA breach rate by customer segment
-- Business question: Which customer segments have the
-- highest recorded SLA breach percentage?

SELECT
    cs.segment_name,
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
JOIN dim_customer_segment cs
    ON f.segment_id = cs.segment_id
GROUP BY cs.segment_name
ORDER BY recorded_breach_percentage DESC;


-- ============================================================
-- END OF GROUP 5
-- ============================================================
