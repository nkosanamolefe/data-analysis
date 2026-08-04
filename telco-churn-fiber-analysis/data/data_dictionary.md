# Data Dictionary: Churn Risk & Fiber Rollout Database

This data dictionary details the structure, column constraints, data types, and business logic for the tables and views stored in the `telco_churn_db` PostgreSQL instance.

---

## 1. Table: `subscribers`

This table serves as the primary master record for all telecommunications subscribers, containing demographic, regional, and current product information.

| Column Name              | PostgreSQL Data Type | Key Type    | Nullable? | Description / Business Rules                                                   |
| :----------------------- | :------------------- | :---------- | :-------- | :----------------------------------------------------------------------------- |
| `customer_id`          | `VARCHAR(50)`      | Primary Key | No        | Unique identifier for each subscriber.                                         |
| `gender`               | `VARCHAR(10)`      | -           | Yes       | Subscriber's gender (`Male`, `Female`).                                    |
| `senior_citizen`       | `INT`              | -           | Yes       | Indicator if the subscriber is a senior (`1` = Yes, `0` = No).             |
| `partner`              | `VARCHAR(5)`       | -           | Yes       | Indicator if the subscriber has a partner (`Yes`, `No`).                   |
| `dependents`           | `VARCHAR(5)`       | -           | Yes       | Indicator if the subscriber has dependents (`Yes`, `No`).                  |
| `tenure`               | `INT`              | -           | Yes       | Number of months the subscriber has been with the telco.                       |
| `multiple_lines`       | `VARCHAR(50)`      | -           | Yes       | Multiple telephone lines indicator (`Yes`, `No`).                          |
| `internet_service`     | `VARCHAR(50)`      | -           | Yes       | Localized internet service type (`LTE Home Wifi`, `Fiber`, `None`).      |
| `contract`             | `VARCHAR(50)`      | -           | Yes       | Contract duration (`Month-to-month`, `One year`, `Two year`).            |
| `paperless_billing`    | `VARCHAR(5)`       | -           | Yes       | Paperless billing enrollment indicator (`Yes`, `No`).                      |
| `payment_method`       | `VARCHAR(50)`      | -           | Yes       | Preferred payment method.                                                      |
| `monthly_charges`      | `DECIMAL(10, 2)`   | -           | Yes       | Current standard monthly charges (simulated ZAR equivalent).                   |
| `total_charges`        | `DECIMAL(10, 2)`   | -           | Yes       | Cumulative historical charges. Imputed to`0.0` if `tenure` = 0.            |
| `churn`                | `VARCHAR(5)`       | -           | Yes       | Indicates if the customer has historically churned (`Yes`, `No`).          |
| `voice_product`        | `VARCHAR(50)`      | -           | Yes       | Localized voice service indicator (`Airtime Bundles`, `No Voice Service`). |
| `province`             | `VARCHAR(50)`      | -           | Yes       | South African Province of residence (Gauteng, Western Cape, KZN, etc.).        |
| `municipality`         | `VARCHAR(50)`      | -           | Yes       | Local metropolitan municipality name.                                          |
| `fiber_rollout_status` | `VARCHAR(50)`      | -           | Yes       | Neighborhood fiber deployment stage (`Active`, `In-Progress`, `None`).   |

---

## 2. Table: `subscriber_reloads`

This table holds aggregated transactional reload (spend) amounts for prepaid and postpaid mobile accounts divided into two key historical 30-day blocks.

| Column Name          | PostgreSQL Data Type | Key Type    | Nullable? | Description / Business Rules                                             |
| :------------------- | :------------------- | :---------- | :-------- | :----------------------------------------------------------------------- |
| `customer_id`      | `VARCHAR(50)`      | Foreign Key | No        | Maps back to`subscribers.customer_id`.                                 |
| `time_period`      | `VARCHAR(50)`      | -           | Yes       | Identifies historical window:`recent_30_days` or `prior_30_60_days`. |
| `amount_spent_zar` | `DECIMAL(10, 2)`   | -           | Yes       | Total value of airtime and bundle recharges in ZAR during the window.    |

---

## 3. View: `v_subscriber_spend_decline`

*Created via `sql/02_spend_decline.sql`*. This analytical view pivots transaction logs and calculates percentage change in spend over 60 days to evaluate financial decline [1].

| Column Name                 | PostgreSQL Data Type | Source Field / Formula               | Description / Business Rules                                                  |
| :-------------------------- | :------------------- | :----------------------------------- | :---------------------------------------------------------------------------- |
| `customer_id`             | `VARCHAR(50)`      | `subscriber_reloads.customer_id`   | Unique subscriber identifier.                                                 |
| `recent_30_spend`         | `DECIMAL`          | `SUM(amount_spent_zar)`            | Aggregate spend during the last 30 days.                                      |
| `prior_60_spend`          | `DECIMAL`          | `SUM(amount_spent_zar)`            | Aggregate spend between 31 and 60 days ago.                                   |
| `total_60_day_spend`      | `DECIMAL`          | `recent_30_spend + prior_60_spend` | Cumulative spending across the full 60-day window.                            |
| `spend_change_ratio`      | `DECIMAL`          | `(recent - prior) / prior`         | Mathematical ratio of change. Negative indicates spend decline.               |
|  `has_dropped_40_percent` | `INT`              | Flag (0 or 1)                        | **Formula:** `1` if `spend_change_ratio` $\le -0.40$, else `0`. |

---

## 4. View: `v_customer_retention_segments`

*Created via `sql/03_rfm_segmentation.sql`*. The final visual-facing view exposed to Power BI, combining core subscriber dimensions, regional location mapping, spend metrics, and risk flags.

| Column Name              | PostgreSQL Data Type | Source Field / Formula                         | Description / Business Rules                                                                                                                                                                                                                       |
| :----------------------- | :------------------- | :--------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `customer_id`          | `VARCHAR(50)`      | `subscribers.customer_id`                    | Unique subscriber identifier.                                                                                                                                                                                                                      |
| `province`             | `VARCHAR(50)`      | `subscribers.province`                       | South African province. Used for map visuals.                                                                                                                                                                                                      |
| `municipality`         | `VARCHAR(50)`      | `subscribers.municipality`                   | Local municipal jurisdiction [2].                                                                                                                                                                                                                  |
| `contract`             | `VARCHAR(50)`      | `subscribers.contract`                       | Contract type (e.g.,`Month-to-month`).                                                                                                                                                                                                           |
| `internet_service`     | `VARCHAR(50)`      | `subscribers.internet_service`               | Current active localized product (e.g.,`LTE Home Wifi`).                                                                                                                                                                                         |
| `fiber_rollout_status` | `VARCHAR(50)`      | `subscribers.fiber_rollout_status`           | Status of local home fiber installation [2].                                                                                                                                                                                                       |
| `recent_30_spend`      | `DECIMAL`          | `v_subscriber_spend_decline.recent_30_spend` | Total ZAR spent on reloads in the last 30 days.                                                                                                                                                                                                    |
| `spend_change_percent` | `DECIMAL`          | `spend_change_ratio * 100`                   | Percentage change in spend compared to prior month.                                                                                                                                                                                                |
| `monetary_score`       | `INT`              | `NTILE(5)` over `total_60_day_spend`       | Segments users into 5 spending tiers (`5` = Highest spenders, `1` = Lowest).                                                                                                                                                                   |
| `risk_segmentation`    | `VARCHAR`          | Case statement logic                           | **Business Classification:** - `'High Churn Risk'`: If spend has dropped $\ge$ 40% [1]. - `'Medium Risk (Declining)'`: If spend has dropped between 10% and 39%. - `'Low Risk / Stable'`: If spend has remained stable or increased. |
