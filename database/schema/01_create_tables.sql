
-- ============================================================
-- PROJECT: Customer Support Intelligence & Operations
-- DATABASE: support_intelligence
-- PURPOSE: Analytical star schema
-- FACT GRAIN: One row per support ticket
-- ============================================================

-- 1. DIMENSION TABLES

CREATE TABLE IF NOT EXISTS dim_category (
    category_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    category_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_channel (
    channel_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    channel_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_priority (
    priority_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    priority_name VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_status (
    status_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    status_name VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_team (
    team_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    team_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_agent (
    agent_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    agent_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_product (
    product_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_region (
    region_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    region_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_language (
    language_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    language_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_subscription (
    subscription_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    subscription_type VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_customer_segment (
    segment_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    segment_name VARCHAR(100) NOT NULL UNIQUE
);


-- 2. FACT TABLE
-- One record represents one support ticket.

CREATE TABLE IF NOT EXISTS fact_tickets (
    ticket_id BIGINT PRIMARY KEY,

    -- Dimension references
    category_id INTEGER REFERENCES dim_category(category_id),
    channel_id INTEGER REFERENCES dim_channel(channel_id),
    priority_id INTEGER REFERENCES dim_priority(priority_id),
    status_id INTEGER REFERENCES dim_status(status_id),
    team_id INTEGER REFERENCES dim_team(team_id),
    assigned_agent_id INTEGER REFERENCES dim_agent(agent_id),
    resolved_agent_id INTEGER REFERENCES dim_agent(agent_id),
    product_id INTEGER REFERENCES dim_product(product_id),
    region_id INTEGER REFERENCES dim_region(region_id),
    language_id INTEGER REFERENCES dim_language(language_id),
    subscription_id INTEGER REFERENCES dim_subscription(subscription_id),
    segment_id INTEGER REFERENCES dim_customer_segment(segment_id),

    -- Ticket details
    issue_type_id VARCHAR(100),
    issue_description TEXT,
    issue_complexity_score INTEGER,

    -- Customer attributes (no direct customer PII)
    customer_age INTEGER,
    customer_gender VARCHAR(30),
    customer_tenure_months INTEGER,
    previous_tickets INTEGER,

    -- Ticket timestamps
    created_at TIMESTAMPTZ,
    first_resolved_at TIMESTAMPTZ,
    resolved_at TIMESTAMPTZ,
    closed_at TIMESTAMPTZ,

    -- Resolution and response measures
    first_response_time_hours NUMERIC(12, 4),
    resolution_time_hours NUMERIC(12, 4),
    resolution_wallclock_hours NUMERIC(12, 4),
    paused_hours NUMERIC(12, 4),
    reopen_count INTEGER,

    -- SLA information
    sla_target_hours NUMERIC(12, 4),
    sla_breached VARCHAR(10),
    sla_breach_margin NUMERIC(12, 4),

    -- Automation and escalation
    auto_resolved VARCHAR(10),
    escalated_to_human VARCHAR(10),
    escalation_reason VARCHAR(100),

    -- Customer satisfaction
    customer_satisfaction_score NUMERIC(4, 2),

    -- Resolution notes
    resolution_notes TEXT,

    -- Data quality flags
    created_at_invalid BOOLEAN DEFAULT FALSE,
    first_resolved_at_invalid BOOLEAN DEFAULT FALSE,
    resolved_at_invalid BOOLEAN DEFAULT FALSE,
    closed_at_invalid BOOLEAN DEFAULT FALSE,
    resolution_time_hours_negative BOOLEAN DEFAULT FALSE,
    resolution_wallclock_hours_negative BOOLEAN DEFAULT FALSE,
    first_response_time_hours_negative BOOLEAN DEFAULT FALSE,
    paused_hours_negative BOOLEAN DEFAULT FALSE,
    resolved_before_created BOOLEAN DEFAULT FALSE,
    closed_before_created BOOLEAN DEFAULT FALSE,
    first_resolved_before_created BOOLEAN DEFAULT FALSE,
    csat_missing BOOLEAN DEFAULT FALSE,
    resolution_information_missing BOOLEAN DEFAULT FALSE,

    -- Audit timestamp
    loaded_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);


-- 3. INDEXES FOR COMMON ANALYTICAL QUERIES

CREATE INDEX IF NOT EXISTS idx_fact_created_at
    ON fact_tickets(created_at);

CREATE INDEX IF NOT EXISTS idx_fact_category
    ON fact_tickets(category_id);

CREATE INDEX IF NOT EXISTS idx_fact_status
    ON fact_tickets(status_id);

CREATE INDEX IF NOT EXISTS idx_fact_priority
    ON fact_tickets(priority_id);

CREATE INDEX IF NOT EXISTS idx_fact_assigned_agent
    ON fact_tickets(assigned_agent_id);

CREATE INDEX IF NOT EXISTS idx_fact_resolved_agent
    ON fact_tickets(resolved_agent_id);

CREATE INDEX IF NOT EXISTS idx_fact_sla_breached
    ON fact_tickets(sla_breached);


-- 4. CONFIRMATION

SELECT 'Database schema created successfully.' AS message;
