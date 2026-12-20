
-- ============================================================
-- PROJECT: Customer Support Intelligence & Operations
-- FILE: 01_ticket_volume_and_trends.sql
-- PURPOSE: Analyse ticket volume and creation trends
-- ============================================================


-- Q1. What is the total number of tickets?
SELECT
    COUNT(*) AS total_tickets
FROM fact_tickets;


-- Q2. How many tickets are created each day?
SELECT
    DATE(created_at) AS ticket_date,
    COUNT(*) AS total_tickets
FROM fact_tickets
GROUP BY DATE(created_at)
ORDER BY ticket_date;


-- Q3. How many tickets are created each month?
SELECT
    DATE_TRUNC('month', created_at)::DATE AS ticket_month,
    COUNT(*) AS total_tickets
FROM fact_tickets
GROUP BY DATE_TRUNC('month', created_at)
ORDER BY ticket_month;


-- Q4. How many tickets are created each year?
SELECT
    EXTRACT(YEAR FROM created_at) AS ticket_year,
    COUNT(*) AS total_tickets
FROM fact_tickets
GROUP BY EXTRACT(YEAR FROM created_at)
ORDER BY ticket_year;


-- Q5. What is the average number of tickets created per day?
WITH daily_tickets AS (
    SELECT
        DATE(created_at) AS ticket_date,
        COUNT(*) AS total_tickets
    FROM fact_tickets
    GROUP BY DATE(created_at)
)
SELECT
    ROUND(AVG(total_tickets), 2) AS avg_daily_tickets
FROM daily_tickets;


-- Q6. Which days of the week receive the most tickets?
SELECT
    TRIM(TO_CHAR(created_at, 'Day')) AS day_of_week,
    EXTRACT(ISODOW FROM created_at) AS day_number,
    COUNT(*) AS total_tickets
FROM fact_tickets
GROUP BY
    TRIM(TO_CHAR(created_at, 'Day')),
    EXTRACT(ISODOW FROM created_at)
ORDER BY total_tickets DESC;


-- Q7. What is the ticket volume by hour of the day?
SELECT
    EXTRACT(HOUR FROM created_at) AS ticket_hour,
    COUNT(*) AS total_tickets
FROM fact_tickets
GROUP BY EXTRACT(HOUR FROM created_at)
ORDER BY ticket_hour;


-- Q8. How has ticket volume changed compared with the previous month?
WITH monthly_tickets AS (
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
    FROM monthly_tickets
)
SELECT
    ticket_month,
    total_tickets,
    previous_month_tickets,
    total_tickets - previous_month_tickets AS change_in_tickets,
    ROUND(
        100.0 * (total_tickets - previous_month_tickets)
        / NULLIF(previous_month_tickets, 0),
        2
    ) AS percentage_change
FROM monthly_comparison
ORDER BY ticket_month;


-- Q9. What percentage of all tickets was created in each month?
WITH monthly_tickets AS (
    SELECT
        DATE_TRUNC('month', created_at)::DATE AS ticket_month,
        COUNT(*) AS total_tickets
    FROM fact_tickets
    GROUP BY DATE_TRUNC('month', created_at)
)
SELECT
    ticket_month,
    total_tickets,
    ROUND(
        100.0 * total_tickets / SUM(total_tickets) OVER (),
        2
    ) AS percentage_of_total
FROM monthly_tickets
ORDER BY ticket_month;


-- Q10. What is the cumulative ticket volume over time?
WITH daily_tickets AS (
    SELECT
        DATE(created_at) AS ticket_date,
        COUNT(*) AS daily_tickets
    FROM fact_tickets
    GROUP BY DATE(created_at)
)
SELECT
    ticket_date,
    daily_tickets,
    SUM(daily_tickets) OVER (
        ORDER BY ticket_date
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS cumulative_tickets
FROM daily_tickets
ORDER BY ticket_date;
