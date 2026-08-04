-- Create the Subscribers Table
CREATE TABLE subscribers (
    customer_id VARCHAR(50) PRIMARY KEY,
    gender VARCHAR(10),
    senior_citizen INT,
    partner VARCHAR(5),
    dependents VARCHAR(5),
    tenure INT,
    multiple_lines VARCHAR(50),
    internet_service VARCHAR(50), -- Map to "LTE Home Wifi", "Fiber", "None"
    contract VARCHAR(50),
    paperless_billing VARCHAR(5),
    payment_method VARCHAR(50),
    monthly_charges DECIMAL(10, 2),
    total_charges DECIMAL(10, 2),
    churn VARCHAR(5),
    voice_product VARCHAR(50),     -- Map to "Airtime Bundles"
    province VARCHAR(50),
    municipality VARCHAR(50),
    fiber_rollout_status VARCHAR(50) -- "Active", "In-Progress", "None"
);

-- Create the Subscriber Reloads Table
CREATE TABLE subscriber_reloads (
    customer_id VARCHAR(50),
    time_period VARCHAR(50),         -- "recent_30_days" or "prior_30_60_days"
    amount_spent_zar DECIMAL(10, 2),
    FOREIGN KEY (customer_id) REFERENCES subscribers(customer_id)
);