-- Calculate RFM tiers by joining subscriber metadata with our spend decline view

CREATE OR REPLACE VIEW v_customer_retention_segments AS
WITH customer_activity AS (
    SELECT
        customer_id,
        COUNT(*) AS reload_count,
        SUM(CASE WHEN time_period = 'recent_30_days' THEN 1 ELSE 0 END) AS recent_period_count
    FROM subscriber_reloads
    GROUP BY customer_id
),
rfm_scores AS (
    SELECT
        sd.customer_id,
        sd.recent_30_spend,
        sd.prior_60_spend,
        sd.total_60_day_spend,
        sd.spend_change_ratio,
        ca.reload_count,
        CASE
            WHEN ca.recent_period_count > 0 THEN 5
            WHEN ca.reload_count > 0 THEN 3
            ELSE 1
        END AS recency_score,
        CASE
            WHEN ca.reload_count >= 4 THEN 5
            WHEN ca.reload_count >= 2 THEN 3
            ELSE 1
        END AS frequency_score,
        NTILE(5) OVER (ORDER BY sd.total_60_day_spend DESC) AS monetary_score
    FROM v_subscriber_spend_decline sd
    LEFT JOIN customer_activity ca
        ON sd.customer_id = ca.customer_id
)
SELECT
    s.customer_id,
    s.province,
    s.municipality,
    s.contract,
    s.internet_service,
    s.fiber_rollout_status,
    rs.recent_30_spend,
    ROUND(rs.spend_change_ratio * 100, 2) AS spend_change_percent,
    rs.recency_score,
    rs.frequency_score,
    rs.monetary_score,
    CONCAT(rs.recency_score, '-', rs.frequency_score, '-', rs.monetary_score) AS rfm_segment,
    CASE
        WHEN rs.spend_change_ratio <= -0.40 THEN 'High Churn Risk'
        WHEN rs.spend_change_ratio BETWEEN -0.39 AND -0.10 THEN 'Medium Risk (Declining)'
        ELSE 'Low Risk / Stable'
    END AS risk_segmentation
FROM subscribers s
JOIN rfm_scores rs
    ON s.customer_id = rs.customer_id;

-- note: the current schema does not have a true transaction date column, so recency is being approximated from recent-period activity rather than from an exact last-activity date.