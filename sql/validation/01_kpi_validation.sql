
-- ============================================================
-- CUSTOMER SUPPORT INTELLIGENCE PLATFORM
-- KPI VALIDATION - GROUP 1
-- Ticket Volume, Response, Resolution and SLA
-- ============================================================


-- KPI 1: TOTAL UNIQUE TICKETS

SELECT
    COUNT(DISTINCT ticket_id) AS total_tickets
FROM fact_tickets;


-- KPI 2: DAILY TICKET VOLUME

SELECT
    DATE(created_at) AS ticket_date,
    COUNT(DISTINCT ticket_id) AS daily_tickets
FROM fact_tickets
GROUP BY DATE(created_at)
ORDER BY ticket_date;


-- KPI 3: MONTHLY TICKET VOLUME

SELECT
    DATE_TRUNC('month', created_at)::DATE AS ticket_month,
    COUNT(DISTINCT ticket_id) AS monthly_tickets
FROM fact_tickets
GROUP BY DATE_TRUNC('month', created_at)
ORDER BY ticket_month;


-- KPI 4: MONTH-OVER-MONTH TICKET GROWTH

WITH monthly_volume AS (
    SELECT
        DATE_TRUNC('month', created_at)::DATE AS ticket_month,
        COUNT(DISTINCT ticket_id) AS monthly_tickets
    FROM fact_tickets
    GROUP BY DATE_TRUNC('month', created_at)
),

monthly_comparison AS (
    SELECT
        ticket_month,
        monthly_tickets,
        LAG(monthly_tickets) OVER (
            ORDER BY ticket_month
        ) AS previous_month_tickets
    FROM monthly_volume
)

SELECT
    ticket_month,
    monthly_tickets,
    previous_month_tickets,
    ROUND(
        (
            (monthly_tickets - previous_month_tickets)::NUMERIC
            / NULLIF(previous_month_tickets, 0)
        ) * 100,
        2
    ) AS mom_growth_percentage
FROM monthly_comparison
ORDER BY ticket_month;


-- KPI 5: AVERAGE FIRST RESPONSE TIME

SELECT
    COUNT(*) AS valid_ticket_count,
    ROUND(AVG(first_response_time_hours)::NUMERIC, 2)
        AS average_first_response_hours
FROM fact_tickets
WHERE first_response_time_hours IS NOT NULL
  AND first_response_time_hours >= 0;


-- KPI 6: MEDIAN FIRST RESPONSE TIME

SELECT
    ROUND(
        PERCENTILE_CONT(0.5) WITHIN GROUP (
            ORDER BY first_response_time_hours
        )::NUMERIC,
        2
    ) AS median_first_response_hours
FROM fact_tickets
WHERE first_response_time_hours IS NOT NULL
  AND first_response_time_hours >= 0;


-- KPI 7: AVERAGE RESOLUTION TIME

SELECT
    COUNT(*) AS valid_resolution_tickets,
    ROUND(AVG(resolution_time_hours)::NUMERIC, 2)
        AS average_resolution_hours
FROM fact_tickets
WHERE resolution_time_hours IS NOT NULL
  AND resolution_time_hours >= 0;


-- KPI 8: MEDIAN RESOLUTION TIME

SELECT
    ROUND(
        PERCENTILE_CONT(0.5) WITHIN GROUP (
            ORDER BY resolution_time_hours
        )::NUMERIC,
        2
    ) AS median_resolution_hours
FROM fact_tickets
WHERE resolution_time_hours IS NOT NULL
  AND resolution_time_hours >= 0;


-- KPI 9: SLA BREACH RATE
-- Denominator includes only known Yes/No statuses.

SELECT
    COUNT(*) FILTER (
        WHERE sla_breached = 'Yes'
    ) AS breached_tickets,

    COUNT(*) FILTER (
        WHERE sla_breached IN ('Yes', 'No')
    ) AS known_sla_tickets,

    COUNT(*) FILTER (
        WHERE sla_breached IS NULL
    ) AS missing_sla_status,

    ROUND(
        (
            COUNT(*) FILTER (
                WHERE sla_breached = 'Yes'
            )::NUMERIC
            /
            NULLIF(
                COUNT(*) FILTER (
                    WHERE sla_breached IN ('Yes', 'No')
                ),
                0
            )
        ) * 100,
        2
    ) AS sla_breach_percentage

FROM fact_tickets;


-- KPI 10: SLA BREACH TICKET COUNT

SELECT
    COUNT(*) AS sla_breach_ticket_count
FROM fact_tickets
WHERE sla_breached = 'Yes';


-- ============================================================
-- END OF KPI VALIDATION GROUP 1
-- ============================================================
