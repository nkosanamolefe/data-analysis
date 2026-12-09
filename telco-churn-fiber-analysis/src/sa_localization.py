 # src/sa_localization.py
import numpy as np
import pandas as pd


def localize_products(df: pd.DataFrame) -> pd.DataFrame:
    """Maps generic telecom offerings to South African naming conventions."""
    localized_df = df.copy()

    # 1. Map Internet offerings
    product_mapping = {
        "DSL": "LTE Home Wifi",
        "Fiber optic": "Fiber",
        "No": "None",
    }
    if "InternetService" in localized_df.columns:
        localized_df["InternetService"] = localized_df["InternetService"].map(
            product_mapping
        )

    # 2. Add Voice Product details based on PhoneService
    if "PhoneService" in localized_df.columns:
        localized_df["VoiceProduct"] = localized_df["PhoneService"].apply(
            lambda x: (
                "Airtime Bundles" if x == "Yes" else "No Voice Service"
            )
        )
        # Drop the redundant PhoneService column
        localized_df.drop(columns=["PhoneService"], inplace=True)

    return localized_df


def assign_sa_geography(df: pd.DataFrame) -> pd.DataFrame:
    """Distributes customer base realistically across South African provinces."""
    geo_df = df.copy()

    # Distribution based on approximate active subscriber base weightings
    geo_structure = {
        "Gauteng": {
            "weight": 0.40,
            "cities": [
                "City of Johannesburg",
                "City of Tshwane",
                "Ekurhuleni",
            ],
        },
        "Western Cape": {
            "weight": 0.30,
            "cities": ["City of Cape Town", "Stellenbosch", "George"],
        },
        "KwaZulu-Natal": {
            "weight": 0.20,
            "cities": ["eThekwini", "Msunduzi"],
        },
        "Eastern Cape": {
            "weight": 0.06,
            "cities": ["Nelson Mandela Bay", "Buffalo City"],
        },
        "Free State": {
            "weight": 0.04,
            "cities": ["Mangaung"],
        },
    }

    provinces = list(geo_structure.keys())
    province_weights = [geo_structure[p]["weight"] for p in provinces]

    # Deterministically seed for repeatable localized generation
    np.random.seed(42)

    assigned_provinces = np.random.choice(
        provinces, size=len(geo_df), p=province_weights
    )
    assigned_cities = []

    for prov in assigned_provinces:
        cities = geo_structure[prov]["cities"]
        assigned_cities.append(np.random.choice(cities))

    geo_df["Province"] = assigned_provinces
    geo_df["Municipality"] = assigned_cities

    return geo_df


def simulate_fiber_infrastructure(df: pd.DataFrame) -> pd.DataFrame:
    """Assigns realistic local fiber infrastructure deployment statuses

    linked to geographic regions.
    """
    fiber_df = df.copy()

    def assign_status(row):
        # Customers already using Fiber must have active infrastructure
        if row["InternetService"] == "Fiber":
            return "Active"

        # Apply regional rollout likelihood
        if row["Province"] in ["Gauteng", "Western Cape"]:
            return np.random.choice(
                ["Active", "In-Progress", "None"], p=[0.50, 0.35, 0.15]
            )
        elif row["Province"] == "KwaZulu-Natal":
            return np.random.choice(
                ["Active", "In-Progress", "None"], p=[0.30, 0.40, 0.30]
            )
        else:
            return np.random.choice(
                ["Active", "In-Progress", "None"], p=[0.15, 0.25, 0.60]
            )

    fiber_df["Fiber_Rollout_Status"] = fiber_df.apply(
        assign_status, axis=1
    )
    return fiber_df


def run_localization_pipeline(df: pd.DataFrame) -> pd.DataFrame:
    """Executes the complete South African transformation pipeline."""
    print("Beginning South African localization pipeline...")
    step1 = localize_products(df)
    step2 = assign_sa_geography(step1)
    step3 = simulate_fiber_infrastructure(step2)
    print(
        f"Localization pipeline execution complete. Transformed shape: {step3.shape}"
    )
    return step3


if __name__ == "__main__":
    # Simple standalone check
    from data_cleaning import clean_telecom_data

    try:
        raw = pd.read_csv("../data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv")
        clean = clean_telecom_data(raw)
        localized = run_localization_pipeline(clean)
        print("\nLocalized sample output:")
        print(
            localized[
                [
                    "Province",
                    "Municipality",
                    "InternetService",
                    "VoiceProduct",
                    "Fiber_Rollout_Status",
                ]
            ].head()
        )
    except FileNotFoundError:
        print(
            "Raw file not found. Standalone pipeline testing requires mock or original CSV."
        )