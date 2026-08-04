-- Create a reusable view that isolates the spend decline calculation

CREATE VIEW v_subscriber_spend_decline AS
WITH SpendPivot AS (
    SELECT 
        customer_id,
        SUM(CASE WHEN time_period = 'recent_30_days' THEN amount_spent_zar ELSE 0 END) AS recent_30_spend,
        SUM(CASE WHEN time_period = 'prior_30_60_days' THEN amount_spent_zar ELSE 0 END) AS prior_60_spend
    FROM subscriber_reloads
    GROUP BY customer_id
)
SELECT 
    customer_id,
    recent_30_spend,
    prior_60_spend,
    (recent_30_spend + prior_60_spend) AS total_60_day_spend,
    CASE 
        WHEN prior_60_spend = 0 THEN 0.0
        ELSE ROUND(((recent_30_spend - prior_60_spend) / prior_60_spend), 4)
    END AS spend_change_ratio,
    CASE 
        -- Mathematical indicator: 1 if dropped more than 40%
        WHEN prior_60_spend > 0 AND ((recent_30_spend - prior_60_spend) / prior_60_spend) <= -0.40 THEN 1
        ELSE 0
    END AS has_dropped_40_percent
FROM SpendPivot;