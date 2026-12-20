
-- ============================================================
-- PROJECT: Customer Support Intelligence & Operations
-- FILE: 09_time_based_operational_trend_analysis.sql
-- PURPOSE: Time-Based and Operational Trend Analysis
-- ============================================================


-- Q1. Monthly ticket volume trend
-- Business question: How has ticket volume changed
-- month by month?

SELECT
    DATE_TRUNC('month', created_at)::DATE AS ticket_month,
    COUNT(*) AS total_tickets
FROM fact_tickets
GROUP BY DATE_TRUNC('month', created_at)
ORDER BY ticket_month;


-- Q2. Quarterly ticket volume trend
-- Business question: Which quarters experienced
-- the highest ticket volume?

SELECT
    EXTRACT(YEAR FROM created_at)::INT AS ticket_year,
    EXTRACT(QUARTER FROM created_at)::INT AS ticket_quarter,
    COUNT(*) AS total_tickets
FROM fact_tickets
GROUP BY
    EXTRACT(YEAR FROM created_at),
    EXTRACT(QUARTER FROM created_at)
ORDER BY
    ticket_year,
    ticket_quarter;


-- Q3. Month-over-month ticket growth
-- Business question: How much has ticket volume
-- increased or decreased compared with the previous month?

WITH monthly_volume AS (
    SELECT
        DATE_TRUNC('month', created_at)::DATE AS ticket_month,
        COUNT(*) AS total_tickets
    FROM fact_tickets
    GROUP BY DATE_TRUNC('month', created_at)
),
monthly_comparison AS (
    SELECT
        ticket_month,
        total_tickets,
        LAG(total_tickets) OVER (
            ORDER BY ticket_month
        ) AS previous_month_tickets
    FROM monthly_volume
)
SELECT
    ticket_month,
    total_tickets,
    previous_month_tickets,
    total_tickets - previous_month_tickets AS ticket_change,
    ROUND(
        100.0 * (
            total_tickets - previous_month_tickets
        ) / NULLIF(previous_month_tickets, 0),
        2
    ) AS month_over_month_growth_percentage
FROM monthly_comparison
ORDER BY ticket_month;


-- Q4. Weekday versus weekend ticket distribution
-- Business question: How does support demand differ
-- between weekdays and weekends?

SELECT
    CASE
        WHEN EXTRACT(ISODOW FROM created_at) IN (6, 7)
            THEN 'Weekend'
        ELSE 'Weekday'
    END AS day_type,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) / SUM(COUNT(*)) OVER (),
        2
    ) AS ticket_percentage,
    ROUND(
        COUNT(*)::NUMERIC /
        COUNT(DISTINCT created_at::DATE),
        2
    ) AS average_tickets_per_active_day
FROM fact_tickets
GROUP BY
    CASE
        WHEN EXTRACT(ISODOW FROM created_at) IN (6, 7)
            THEN 'Weekend'
        ELSE 'Weekday'
    END
ORDER BY
    CASE
        WHEN
            CASE
                WHEN EXTRACT(ISODOW FROM created_at) IN (6, 7)
                    THEN 'Weekend'
                ELSE 'Weekday'
            END = 'Weekday'
            THEN 1
        ELSE 2
    END;


-- Q5. Hourly ticket distribution
-- Business question: During which hours are tickets
-- most frequently created?

SELECT
    EXTRACT(HOUR FROM created_at)::INT AS ticket_hour,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) / SUM(COUNT(*)) OVER (),
        2
    ) AS ticket_percentage
FROM fact_tickets
GROUP BY EXTRACT(HOUR FROM created_at)
ORDER BY ticket_hour;


-- Q6. Monthly recorded SLA breach trend
-- Business question: How has the recorded SLA breach
-- percentage changed month by month?

SELECT
    DATE_TRUNC('month', created_at)::DATE AS ticket_month,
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
GROUP BY DATE_TRUNC('month', created_at)
ORDER BY ticket_month;


-- Q7. Monthly escalation trend
-- Business question: How has the human escalation
-- percentage changed over time?

SELECT
    DATE_TRUNC('month', created_at)::DATE AS ticket_month,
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
GROUP BY DATE_TRUNC('month', created_at)
ORDER BY ticket_month;


-- Q8. Monthly customer satisfaction trend
-- Business question: How has recorded customer
-- satisfaction changed over time?

SELECT
    DATE_TRUNC('month', created_at)::DATE AS ticket_month,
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
GROUP BY DATE_TRUNC('month', created_at)
ORDER BY ticket_month;


-- Q9. Monthly average resolution time trend
-- Business question: Has the average recorded
-- resolution time improved or worsened over time?

SELECT
    DATE_TRUNC('month', created_at)::DATE AS ticket_month,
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
GROUP BY DATE_TRUNC('month', created_at)
ORDER BY ticket_month;


-- Q10. Monthly automatic resolution trend
-- Business question: How has the recorded automatic
-- resolution percentage changed over time?

SELECT
    DATE_TRUNC('month', created_at)::DATE AS ticket_month,
    COUNT(*) AS total_tickets,
    COUNT(*) FILTER (
        WHERE auto_resolved = 'Yes'
    ) AS automatically_resolved_tickets,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE auto_resolved = 'Yes'
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS automation_percentage
FROM fact_tickets
GROUP BY DATE_TRUNC('month', created_at)
ORDER BY ticket_month;


-- ============================================================
-- END OF GROUP 9
-- ============================================================
