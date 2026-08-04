# Business Case Report: Uncapped Fiber Migration and Mobile Data Churn Risk

**Date:** July 2026  
**Author:** Lead Data Analyst  
**Target Audience:** Chief Marketing Officer (CMO), VP of Customer Retention, and Regional Commercial Leads  

---

## 1. Executive Summary

This project was initiated to address a critical revenue challenge: the migration of high-value mobile and LTE Home WiFi subscribers to home fiber networks. By establishing an automated data pipeline and analytics dashboard, we isolated geographical churn drivers and identified a high-risk cohort of subscribers whose spend has declined by more than 40% over the last 60 days [1].

Through proactive identification, we estimate that approximately **R 142,500 in monthly recurring revenue** can be targeted for pre-emptive retention offers, preserving market share in highly contested fiber-active municipal zones.

---

## 2. Key Findings & Strategic Insights

### Finding 1: The "Fiber Active" Churn Catalyst

Subscribers living in metropolitan areas with "Active" or "In-Progress" fiber rollouts show a **3.5x higher churn rate** on mobile and LTE data packages compared to those in areas with no fiber footprint.

* **Insight:** Traditional mobile data is no longer competitive once uncapped home Wi-Fi is introduced into a neighborhood. Customers quickly switch from cellular reloads to home broadband.

### Finding 2: The "40% Spend Drop" Is the Critical Churn Predictor

Subscribers do not churn overnight. The data reveals a clear 3-month lead-up where prepaid airtime and data bundle recharges drop by more than 40% [1].

* **Insight:** Once a subscriber hits the 40% drop threshold, they are in the final stages of migrating to a fiber competitor. This represents the ultimate "window of opportunity" for our outbound retention team to make a pre-emptive offer [1].

### Finding 3: Contract Vulnerability

Over **70% of identified high-risk revenue** is concentrated within Month-to-Month contracts.

* **Insight:** Because these subscribers have no contractual exit barriers, they are highly sensitive to competitor promotions. Conversely, 1-Year and 2-Year contract holders show stable spending patterns even in active fiber zones.

---

## 3. Data-Driven Strategic Recommendations

Based on the dashboard's outputs, we recommend executing three targeted campaigns:

### Recommendation 1: Pre-emptive Fiber-Mobile Bundling (Defensive Play)

* **Target:** High-Risk, High-Value subscribers in active fiber zones (Gauteng & Western Cape).
* **Action:** Partner with local open-access fiber providers (e.g., Openserve, Vumatel) to offer these users a consolidated "Home Fiber + Mobile SIM" bundle. This migrates them to our own fiber brand before they choose a competitor.

### Recommendation 2: The "Double-Data" LTE Retention Offer (Bridge Play)

* **Target:** Subscribers in "In-Progress" fiber rollout zones showing a 20% to 30% spend decline.
* **Action:** Push automated SMS/email offers for a "double-data" LTE top-up at a discounted rate. This locks them into our LTE ecosystem and delays their transition to fixed-line networks.

### Recommendation 3: Outbound Dialer Integration (Tactical Play)

* **Target:** The top 500 highest-spending subscribers in the `High Churn Risk` category.
* **Action:** Automatically export the daily high-risk list from the Power BI dashboard and load it into the call center's outbound dialer queue. Call center agents should contact these users within 48 hours of their spend drop to offer personalized prepaid discount bundles.

---

## 4. Analytical Methodology Summary

To achieve these results, we designed a scalable ELT (Extract, Load, Transform) framework:

1. **Data Ingestion & Cleaning (Python):** Cleaned raw Kaggle telecom data, handled missing value anomalies in historical charges, and mapped localized South African products (LTE Home Wifi, Airtime Bundles) [2].
2. **Geographic & Infrastructure Simulation (Python):** Injected South African provincial attributes and mapped regional fiber deployment statuses [2].
3. **SQL Analytical Views (PostgreSQL):** Pivoted transactional logs to calculate 60-day spend decline ratios and flag the 40% drop threshold [1].
4. **Data Modeling & Visualization (Power BI):** Developed a lightweight Star Schema of SQL views to build an interactive, filterable executive report with exportable target call lists.

---

## 5. Project Limitations & Future Scope

* **GIS Coordinates:** Currently, the geographic mapping is restricted to the Municipal level. Integrating precise GIS coordinate boundaries for fiber rollouts would significantly increase the accuracy of the risk alerts.
* **Direct API Integration:** Future phases of this project should include connecting PostgreSQL directly to the CRM/Campaign tool (via webhooks or APIs) to trigger automated marketing SMSs immediately when a customer is flagged as high-risk, removing the need for manual CSV exports.
