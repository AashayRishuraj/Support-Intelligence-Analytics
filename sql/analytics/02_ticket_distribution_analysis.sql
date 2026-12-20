
-- ============================================================
-- PROJECT: Customer Support Intelligence & Operations
-- FILE: 02_ticket_distribution_analysis.sql
-- PURPOSE: Understand how support tickets are distributed
-- ============================================================


-- Q1. Ticket distribution by category
-- Business question: Which support categories receive the
-- highest number of tickets?

SELECT
    c.category_name,
    COUNT(*) AS total_tickets
FROM fact_tickets f
JOIN dim_category c
    ON f.category_id = c.category_id
GROUP BY c.category_name
ORDER BY total_tickets DESC;


-- Q2. Ticket distribution by priority
-- Business question: What proportion of tickets are high,
-- medium, or low priority?

SELECT
    p.priority_name,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) / SUM(COUNT(*)) OVER (),
        2
    ) AS ticket_percentage
FROM fact_tickets f
JOIN dim_priority p
    ON f.priority_id = p.priority_id
GROUP BY p.priority_name
ORDER BY total_tickets DESC;


-- Q3. Ticket distribution by support channel
-- Business question: Which channels do customers use most?

SELECT
    ch.channel_name,
    COUNT(*) AS total_tickets
FROM fact_tickets f
JOIN dim_channel ch
    ON f.channel_id = ch.channel_id
GROUP BY ch.channel_name
ORDER BY total_tickets DESC;


-- Q4. Ticket distribution by status
-- Business question: What is the current distribution of
-- tickets across different statuses?

SELECT
    s.status_name,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) / SUM(COUNT(*)) OVER (),
        2
    ) AS ticket_percentage
FROM fact_tickets f
JOIN dim_status s
    ON f.status_id = s.status_id
GROUP BY s.status_name
ORDER BY total_tickets DESC;


-- Q5. Ticket distribution by product
-- Business question: Which products generate the most
-- customer support requests?

SELECT
    pr.product_name,
    COUNT(*) AS total_tickets
FROM fact_tickets f
JOIN dim_product pr
    ON f.product_id = pr.product_id
GROUP BY pr.product_name
ORDER BY total_tickets DESC;


-- Q6. Ticket distribution by region
-- Business question: Which geographical regions generate
-- the highest support demand?

SELECT
    r.region_name,
    COUNT(*) AS total_tickets
FROM fact_tickets f
JOIN dim_region r
    ON f.region_id = r.region_id
GROUP BY r.region_name
ORDER BY total_tickets DESC;


-- Q7. Ticket distribution by customer segment
-- Business question: Which customer segments raise the
-- most support tickets?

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


-- Q8. Top 10 most frequent issue types
-- Business question: Which issue types occur most frequently?

SELECT
    issue_type_id,
    COUNT(*) AS total_tickets
FROM fact_tickets
GROUP BY issue_type_id
ORDER BY total_tickets DESC
LIMIT 10;


-- Q9. Category contribution to total ticket volume
-- Business question: What percentage of all tickets does
-- each support category contribute?

SELECT
    c.category_name,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) / SUM(COUNT(*)) OVER (),
        2
    ) AS contribution_percentage
FROM fact_tickets f
JOIN dim_category c
    ON f.category_id = c.category_id
GROUP BY c.category_name
ORDER BY contribution_percentage DESC;


-- Q10. Ticket distribution by category and priority
-- Business question: Which categories receive the greatest
-- number of high-priority and other priority tickets?

SELECT
    c.category_name,
    p.priority_name,
    COUNT(*) AS total_tickets,
    ROUND(
        100.0 * COUNT(*) /
        SUM(COUNT(*)) OVER (),
        2
    ) AS overall_ticket_percentage
FROM fact_tickets f
JOIN dim_category c
    ON f.category_id = c.category_id
JOIN dim_priority p
    ON f.priority_id = p.priority_id
GROUP BY
    c.category_name,
    p.priority_name
ORDER BY
    c.category_name,
    total_tickets DESC;
