# South African Telco Churn Risk & Fiber Rollout Analysis

This repository contains an end-to-end data analytics project addressing a major challenge faced by South African telecommunications operators: customer retention as consumers migrate from mobile/LTE data bundles to home fiber networks.

By analyzing prepaid/postpaid spending declines and mapping them against localized fiber rollout statuses, this project enables retention teams to identify high-risk subscribers and execute targeted retention offers.

---

## 1. Project Overview & Business Case

### The Problem

With the rapid expansion of fiber infrastructure in South African metropolitan areas (e.g., Gauteng, Western Cape, KwaZulu-Natal), consumers are increasingly migrating from traditional mobile voice and LTE data bundles to high-speed uncapped home fiber networks. This trend causes mobile data drop-off and overall subscriber churn.

### The Solution

This project establishes a data pipeline and interactive business intelligence dashboard to:

1. **Identify Spending Decline:** Detect subscribers whose airtime reloads have dropped by more than 40% over the last 60 days.
2. **Contextualize Geography:** Map subscriber metrics to South African provinces and municipalities.
3. **Analyze Fiber Proximity:** Classify local fiber deployment progress (Active, In-Progress, None) to identify where rollout drives departure.
4. **Deliver Actionable Target Lists:** Generate a daily exportable high-risk subscriber list for outbound call center campaigns.

---

## 2. Directory Structure

```text
telco-churn-fiber-analysis/
│
├── README.md                  # Project documentation (this file)
├── requirements.txt           # Python dependency file
├── .gitignore                 # Standard git exclusions (ignores .env and data/)
│
├── config/                    # Configuration settings
│   └── database_config.yaml   # Local settings (unused if using .env)
│
├── data/                      # Local data storage (Excluded from Git tracking)
│   ├── raw/                   # Raw unmodified source CSV files
│   └── processed/             # Cleaned files post-Python transformation
│
├── notebooks/                 # Jupyter Notebooks for exploration and testing
│   ├── 1.0-eda-initial-exploration.ipynb
│   └── 2.0-sa-localization-test.ipynb
│
├── src/                       # Production-ready Python modules
│   ├── __init__.py
│   ├── data_cleaning.py       # Data cleaning logic (handles missing/types)
│   ├── sa_localization.py     # SA context mapping (provinces, products, fiber status)
│   └── load_to_db.py          # PostgreSQL database loader using SQLAlchemy
│
├── sql/                       # SQL models and views (PostgreSQL)
│   ├── 01_schema_setup.sql    # Table creation DDL
│   ├── 02_rfm_segmentation.sql# RFM segmentation view
│   └── 03_spend_decline.sql   # 60-day spend decline calculations
│
└── dashboards/                # Visual reporting files
    └── power_bi/
        └── Churn_Risk_Dashboard.pbix
```

---

## 3. Technology Stack

* **Data Preparation:** Python 3.10+ (Pandas, NumPy, SQLAlchemy, `python-dotenv`)
* **Database Engine:** PostgreSQL
* **Business Intelligence:** Power BI (Import Mode, DAX, Star Schema Modeling)

---

## 4. Setup & Installation

### Step 1: Clone the Repository & Install Dependencies

Clone this repository to your local machine:

```bash
git clone https://github.com/yourusername/telco-churn-fiber-analysis.git
cd telco-churn-fiber-analysis
```

Install the required Python libraries inside your virtual environment:

```bash
pip install -r requirements.txt
```

### Step 2: Configure Environment Variables

Create a file named `.env` in the root directory of your project to securely store your local database credentials. Use the structure provided below:

```ini
# .env
DB_USER=your_postgres_username
DB_PASSWORD=your_postgres_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=telco_churn_db
```

*(Ensure `.env` is listed in your `.gitignore` to prevent committing passwords to GitHub).*

---

## 5. Pipeline Execution Workflow

### Step 1: Place Source Data

Download a standard telco customer churn dataset (e.g., the Kaggle IBM Telco Churn dataset) and place the raw `.csv` file in:
`data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv`

### Step 2: Run the Python Pipeline

Run the data cleaning and South African localization pipeline to clean the raw data, generate local geographic features, map products, and upload the tables directly to PostgreSQL:

```bash
# Navigate to the source folder and execute the database loader
cd src
python load_to_db.py
```

### Step 3: Set Up PostgreSQL Views

Connect to your local PostgreSQL instance (e.g., via pgAdmin, DBeaver, or psql tool) and execute the SQL scripts in order to create the database views:

1. Run `sql/01_schema_setup.sql` (Creates empty target tables if they do not exist).
2. Run `sql/03_spend_decline.sql` (Creates the foundational view `v_subscriber_spend_decline` which calculates the 40% drop over 60 days) [1].
3. Run `sql/02_rfm_segmentation.sql` (Creates the final visual-facing view `v_customer_retention_segments`).

### Step 4: Open and Connect Power BI

1. Open `dashboards/power_bi/Churn_Risk_Dashboard.pbix` in Power BI Desktop.
2. Go to **Transform Data > Data Source Settings** and edit the credentials of your PostgreSQL connection to match your local host.
3. Click **Refresh** to populate the visuals.

---

## 6. Key Metrics & Calculations

* **Monthly Churn Rate:** The historical percentage of subscribers leaving the mobile platform.
* **ZAR Revenue at Risk:** Sum of monthly spend generated by subscribers flagged as `High Churn Risk` (e.g., those whose spends dropped $\ge$ 40% in an area with active fiber).
* **Local Fiber Rollout Status:** Categorizes suburbs as `Active` (fiber live), `In-Progress` (rollout underway), or `None` to identify structural migration drivers.

---

## 7. License and Acknowledgments

* Base telecom dataset adapted from IBM/Kaggle.
* South African geographic and product distributions modeled for analytical demonstration purposes. This project is intended as a framework for operational retention strategies.
