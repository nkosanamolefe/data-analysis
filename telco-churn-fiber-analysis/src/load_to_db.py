import os
from pathlib import Path

import pandas as pd
import yaml
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine
from sqlalchemy.exc import SQLAlchemyError

# Load environment variables from the .env file
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_PATH = BASE_DIR / "config" / "database_config.yaml"
ENVIRONMENT = os.getenv("APP_ENV", "development")


def load_db_config():
    """Load database settings from the YAML config file for the selected environment."""
    if not CONFIG_PATH.exists():
        raise FileNotFoundError(f"Database config not found at {CONFIG_PATH}")

    with CONFIG_PATH.open("r", encoding="utf-8") as config_file:
        config = yaml.safe_load(config_file) or {}

    env_config = config.get(ENVIRONMENT, {})
    default_config = config.get("default", {})
    merged_config = {**default_config, **env_config}

    return merged_config


DB_CONFIG = load_db_config()
DB_USER = DB_CONFIG.get("username") or os.getenv("DB_USER")
DB_PASSWORD = DB_CONFIG.get("password") or os.getenv("DB_PASSWORD")
DB_HOST = DB_CONFIG.get("host") or os.getenv("DB_HOST", "localhost")
DB_PORT = str(DB_CONFIG.get("port") or os.getenv("DB_PORT", 5432))  # noqa: PLW1508
DB_NAME = DB_CONFIG.get("database") or os.getenv("DB_NAME")

# Ensure critical variables are loaded before continuing
if not all([DB_USER, DB_PASSWORD, DB_NAME]):
    raise ValueError("Database credentials missing. Please check your local config file or .env file.")

# Create the SQLAlchemy connection string
ENGINE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=int(DB_PORT),
    database=DB_NAME,
)

# Define the local file paths
SUBSCRIBERS_CSV = BASE_DIR / "data" / "processed" / "sa_localized_subscribers.csv"
RELOADS_CSV = BASE_DIR / "data" / "processed" / "sa_subscriber_reloads.csv"


def get_db_engine():
    """Establishes and returns a connection engine to PostgreSQL."""
    try:
        engine = create_engine(ENGINE_URL)
        # Test connection
        with engine.connect():
            print("Successfully connected to the PostgreSQL database.")
        return engine
    except SQLAlchemyError as e:
        print(f"Error connecting to database: {e}")
        return None


def load_subscribers(engine):
    """Loads subscriber data, maps columns to snake_case, and appends to DB."""
    if not SUBSCRIBERS_CSV.exists():
        print(f"Error: File not found at {SUBSCRIBERS_CSV}")
        return

    print("Loading subscriber data...")
    df = pd.read_csv(SUBSCRIBERS_CSV)

    # Dictionary mapping pandas dataframe columns to PostgreSQL DDL column names
    column_mapping = {
        'customerID': 'customer_id',
        'gender': 'gender',
        'SeniorCitizen': 'senior_citizen',
        'Partner': 'partner',
        'Dependents': 'dependents',
        'tenure': 'tenure',
        'MultipleLines': 'multiple_lines',
        'InternetService': 'internet_service',
        'Contract': 'contract',
        'PaperlessBilling': 'paperless_billing',
        'PaymentMethod': 'payment_method',
        'MonthlyCharges': 'monthly_charges',
        'TotalCharges': 'total_charges',
        'Churn': 'churn',
        'VoiceProduct': 'voice_product',
        'Province': 'province',
        'Municipality': 'municipality',
        'Fiber_Rollout_Status': 'fiber_rollout_status'
    }

    # Rename the columns to match PostgreSQL DDL
    df = df.rename(columns=column_mapping)

    # Reorder/filter columns to match the PostgreSQL table schema exactly
    db_columns = list(column_mapping.values())
    df = df[db_columns]

    # Handle potentially empty values in TotalCharges
    df['total_charges'] = pd.to_numeric(df['total_charges'], errors='coerce').fillna(0.0)

    try:
        # Load to PostgreSQL. We use if_exists='append' as the tables already exist
        df.to_sql(
            name='subscribers', 
            con=engine, 
            if_exists='append', 
            index=False, 
            method='multi', 
            chunksize=1000
        )
        print(f"Successfully loaded {len(df)} records into the 'subscribers' table.")
    except Exception as e:
        print(f"Failed to load subscribers into the database: {e}")


def load_reloads(engine):
    """Loads transaction reload log into DB."""
    if not RELOADS_CSV.exists():
        print(f"Error: File not found at {RELOADS_CSV}")
        return

    print("Loading subscriber reloads data...")
    df = pd.read_csv(RELOADS_CSV)

    # Check for empty values and ensure data types match DDL
    df['amount_spent_zar'] = pd.to_numeric(df['amount_spent_zar'], errors='coerce').fillna(0.0)

    try:
        df.to_sql(
            name='subscriber_reloads', 
            con=engine, 
            if_exists='append', 
            index=False, 
            method='multi', 
            chunksize=1000
        )
        print(f"Successfully loaded {len(df)} records into the 'subscriber_reloads' table.")
    except Exception as e:  # noqa: BLE001
        print(f"Failed to load reloads into the database: {e}")


if __name__ == "__main__":
    # 1. Initialize the database connection engine
    db_engine = get_db_engine()
    
    if db_engine:
        # 2. Load subscribers table first (due to foreign key dependency on customer_id)
        load_subscribers(db_engine)
        
        # 3. Load subscriber reloads table second
        load_reloads(db_engine)
        
        print("\nDatabase load process completed.")
    else:
        print("Process aborted due to database connection error.")