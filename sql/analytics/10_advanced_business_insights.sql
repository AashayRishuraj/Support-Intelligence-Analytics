
-- ============================================================
-- PROJECT: Customer Support Intelligence & Operations
-- FILE: 10_advanced_business_insights.sql
-- PURPOSE: Advanced Business Insights and Analytical Deep Dive
-- ============================================================


-- Q1. 3-month moving average of ticket volume
-- Business question: What is the smoothed monthly demand trend?

WITH monthly_volume AS (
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
        AVG(total_tickets) OVER (
            ORDER BY ticket_month
            ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
        ),
        2
    ) AS three_month_moving_average
FROM monthly_volume
ORDER BY ticket_month;


-- Q2. Cumulative ticket volume by month
-- Business question: How has total ticket volume accumulated?

WITH monthly_volume AS (
    SELECT
        DATE_TRUNC('month', created_at)::DATE AS ticket_month,
        COUNT(*) AS total_tickets
    FROM fact_tickets
    GROUP BY DATE_TRUNC('month', created_at)
)
SELECT
    ticket_month,
    total_tickets,
    SUM(total_tickets) OVER (
        ORDER BY ticket_month
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS cumulative_tickets
FROM monthly_volume
ORDER BY ticket_month;


-- Q3. Rank ticket categories by volume
-- Business question: Which categories generate the most support demand?

WITH category_volume AS (
    SELECT
        c.category_name,
        COUNT(*) AS total_tickets
    FROM fact_tickets f
    JOIN dim_category c
        ON f.category_id = c.category_id
    GROUP BY c.category_name
)
SELECT
    category_name,
    total_tickets,
    RANK() OVER (
        ORDER BY total_tickets DESC
    ) AS category_rank,
    ROUND(
        100.0 * total_tickets / SUM(total_tickets) OVER (),
        2
    ) AS ticket_percentage
FROM category_volume
ORDER BY category_rank;


-- Q4. Pareto analysis of ticket categories
-- Business question: How much of total ticket volume
-- is contributed by the highest-volume categories?

WITH category_volume AS (
    SELECT
        c.category_name,
        COUNT(*) AS total_tickets
    FROM fact_tickets f
    JOIN dim_category c
        ON f.category_id = c.category_id
    GROUP BY c.category_name
),
pareto AS (
    SELECT
        category_name,
        total_tickets,
        SUM(total_tickets) OVER (
            ORDER BY total_tickets DESC, category_name
        ) AS cumulative_tickets,
        SUM(total_tickets) OVER () AS overall_tickets
    FROM category_volume
)
SELECT
    category_name,
    total_tickets,
    ROUND(
        100.0 * total_tickets / overall_tickets,
        2
    ) AS category_percentage,
    ROUND(
        100.0 * cumulative_tickets / overall_tickets,
        2
    ) AS cumulative_percentage
FROM pareto
ORDER BY total_tickets DESC, category_name;


-- Q5. Rank categories by average resolution time
-- Business question: Which categories take the longest to resolve?

WITH category_resolution AS (
    SELECT
        c.category_name,
        COUNT(f.resolution_time_hours) AS resolved_ticket_count,
        AVG(f.resolution_time_hours) AS avg_resolution_hours,
        PERCENTILE_CONT(0.5)
            WITHIN GROUP (
                ORDER BY f.resolution_time_hours
            ) AS median_resolution_hours
    FROM fact_tickets f
    JOIN dim_category c
        ON f.category_id = c.category_id
    WHERE f.resolution_time_hours >= 0
    GROUP BY c.category_name
)
SELECT
    category_name,
    resolved_ticket_count,
    ROUND(avg_resolution_hours::NUMERIC, 2) AS avg_resolution_hours,
    ROUND(median_resolution_hours::NUMERIC, 2) AS median_resolution_hours,
    RANK() OVER (
        ORDER BY avg_resolution_hours DESC
    ) AS resolution_time_rank
FROM category_resolution
ORDER BY resolution_time_rank;


-- Q6. Identify categories with both high volume and high SLA breach rates
-- Business question: Which categories deserve management attention
-- because they combine substantial demand and SLA risk?

WITH category_metrics AS (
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
        ) AS sla_breach_percentage
    FROM fact_tickets f
    JOIN dim_category c
        ON f.category_id = c.category_id
    GROUP BY c.category_name
),
thresholds AS (
    SELECT
        AVG(total_tickets) AS avg_category_volume,
        AVG(sla_breach_percentage) AS avg_category_breach_rate
    FROM category_metrics
)
SELECT
    cm.category_name,
    cm.total_tickets,
    cm.sla_breach_percentage,
    CASE
        WHEN cm.total_tickets >= t.avg_category_volume
         AND cm.sla_breach_percentage >= t.avg_category_breach_rate
            THEN 'High Volume - High SLA Risk'
        WHEN cm.total_tickets >= t.avg_category_volume
            THEN 'High Volume - Lower SLA Risk'
        WHEN cm.sla_breach_percentage >= t.avg_category_breach_rate
            THEN 'Lower Volume - High SLA Risk'
        ELSE 'Lower Volume - Lower SLA Risk'
    END AS operational_priority
FROM category_metrics cm
CROSS JOIN thresholds t
ORDER BY
    cm.sla_breach_percentage DESC,
    cm.total_tickets DESC;


-- Q7. Identify high-risk ticket issue types
-- Business question: Which issue types combine ticket volume,
-- SLA breaches and longer resolution times?

SELECT
    f.issue_type_id,
    COUNT(*) AS total_tickets,
    COUNT(*) FILTER (
        WHERE f.sla_breached = 'Yes'
    ) AS breached_tickets,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE f.sla_breached = 'Yes'
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS sla_breach_percentage,
    ROUND(
        AVG(f.resolution_time_hours)::NUMERIC,
        2
    ) AS avg_resolution_hours,
    ROUND(
        AVG(f.customer_satisfaction_score)::NUMERIC,
        2
    ) AS avg_csat
FROM fact_tickets f
WHERE f.resolution_time_hours >= 0
GROUP BY f.issue_type_id
HAVING COUNT(*) >= 1000
ORDER BY
    sla_breach_percentage DESC,
    avg_resolution_hours DESC
LIMIT 20;


-- Q8. Compare channel performance against overall averages
-- Business question: Which communication channels perform
-- above or below the overall operational averages?

WITH channel_metrics AS (
    SELECT
        ch.channel_name,
        COUNT(*) AS total_tickets,
        AVG(f.resolution_time_hours) FILTER (
            WHERE f.resolution_time_hours >= 0
        ) AS avg_resolution_hours,
        AVG(f.customer_satisfaction_score) AS avg_csat,
        100.0 * COUNT(*) FILTER (
            WHERE f.sla_breached = 'Yes'
        ) / NULLIF(COUNT(*), 0) AS sla_breach_percentage
    FROM fact_tickets f
    JOIN dim_channel ch
        ON f.channel_id = ch.channel_id
    GROUP BY ch.channel_name
),
overall_metrics AS (
    SELECT
        AVG(resolution_time_hours) FILTER (
            WHERE resolution_time_hours >= 0
        ) AS overall_resolution_hours,
        AVG(customer_satisfaction_score) AS overall_csat,
        100.0 * COUNT(*) FILTER (
            WHERE sla_breached = 'Yes'
        ) / NULLIF(COUNT(*), 0) AS overall_sla_breach_percentage
    FROM fact_tickets
)
SELECT
    cm.channel_name,
    cm.total_tickets,
    ROUND(cm.avg_resolution_hours::NUMERIC, 2) AS avg_resolution_hours,
    ROUND(om.overall_resolution_hours::NUMERIC, 2) AS overall_resolution_hours,
    ROUND(cm.avg_csat::NUMERIC, 2) AS avg_csat,
    ROUND(om.overall_csat::NUMERIC, 2) AS overall_csat,
    ROUND(cm.sla_breach_percentage::NUMERIC, 2) AS channel_sla_breach_percentage,
    ROUND(om.overall_sla_breach_percentage::NUMERIC, 2) AS overall_sla_breach_percentage
FROM channel_metrics cm
CROSS JOIN overall_metrics om
ORDER BY cm.total_tickets DESC;


-- Q9. Identify combinations of priority and category
-- with the highest operational workload
-- Business question: Which priority-category combinations
-- should be investigated first?

SELECT
    c.category_name,
    p.priority_name,
    COUNT(*) AS total_tickets,
    ROUND(
        AVG(f.resolution_time_hours)::NUMERIC,
        2
    ) AS avg_resolution_hours,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE f.sla_breached = 'Yes'
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS sla_breach_percentage,
    ROUND(
        AVG(f.customer_satisfaction_score)::NUMERIC,
        2
    ) AS avg_csat
FROM fact_tickets f
JOIN dim_category c
    ON f.category_id = c.category_id
JOIN dim_priority p
    ON f.priority_id = p.priority_id
WHERE f.resolution_time_hours >= 0
GROUP BY
    c.category_name,
    p.priority_name
HAVING COUNT(*) >= 1000
ORDER BY
    sla_breach_percentage DESC,
    avg_resolution_hours DESC
LIMIT 20;


-- Q10. Operational bottleneck identification
-- Business question: Which support teams combine
-- high resolution time, SLA risk and ticket volume?

WITH team_metrics AS (
    SELECT
        t.team_name,
        COUNT(*) AS total_tickets,
        COUNT(*) FILTER (
            WHERE f.resolution_time_hours >= 0
        ) AS tickets_with_valid_resolution,
        AVG(f.resolution_time_hours) FILTER (
            WHERE f.resolution_time_hours >= 0
        ) AS avg_resolution_hours,
        100.0 * COUNT(*) FILTER (
            WHERE f.sla_breached = 'Yes'
        ) / NULLIF(COUNT(*), 0) AS sla_breach_percentage
    FROM fact_tickets f
    JOIN dim_team t
        ON f.team_id = t.team_id
    GROUP BY t.team_name
),
thresholds AS (
    SELECT
        AVG(total_tickets) AS avg_team_volume,
        AVG(avg_resolution_hours) AS avg_team_resolution,
        AVG(sla_breach_percentage) AS avg_team_sla_breach
    FROM team_metrics
)
SELECT
    tm.team_name,
    tm.total_tickets,
    tm.tickets_with_valid_resolution,
    ROUND(tm.avg_resolution_hours::NUMERIC, 2) AS avg_resolution_hours,
    ROUND(tm.sla_breach_percentage::NUMERIC, 2) AS sla_breach_percentage,
    CASE
        WHEN tm.total_tickets >= th.avg_team_volume
         AND tm.avg_resolution_hours >= th.avg_team_resolution
         AND tm.sla_breach_percentage >= th.avg_team_sla_breach
            THEN 'Potential Operational Bottleneck'
        WHEN tm.total_tickets >= th.avg_team_volume
            THEN 'High Ticket Volume'
        WHEN tm.avg_resolution_hours >= th.avg_team_resolution
            THEN 'Longer Resolution Time'
        WHEN tm.sla_breach_percentage >= th.avg_team_sla_breach
            THEN 'Higher SLA Risk'
        ELSE 'No Elevated Signal'
    END AS operational_assessment
FROM team_metrics tm
CROSS JOIN thresholds th
ORDER BY
    tm.sla_breach_percentage DESC,
    tm.avg_resolution_hours DESC;


-- ============================================================
-- END OF GROUP 10
-- ============================================================
