# src/data_cleaning.py
import pandas as pd
import numpy as np


def clean_telecom_data(df: pd.DataFrame) -> pd.DataFrame:
    """Performs standard data cleaning and structural validation on the raw 

    telecom dataset.
    """
    cleaned_df = df.copy()

    # 1. Clean Column Names (strip whitespace)
    cleaned_df.columns = cleaned_df.columns.str.strip()

    # 2. Handle the "TotalCharges" numeric conversion anomaly.
    # In the Kaggle dataset, rows with tenure = 0 have a blank space ' ' in TotalCharges.
    if "TotalCharges" in cleaned_df.columns:
        # Coerce spaces to NaN
        cleaned_df["TotalCharges"] = pd.to_numeric(
            cleaned_df["TotalCharges"], errors="coerce"
        )

        # Impute missing TotalCharges with 0.0 for brand new subscribers (tenure = 0)
        # For any other NaNs, calculate using tenure * MonthlyCharges
        is_zero_tenure = cleaned_df["tenure"] == 0
        cleaned_df.loc[is_zero_tenure, "TotalCharges"] = 0.0

        other_nans = cleaned_df["TotalCharges"].isna()
        cleaned_df.loc[other_nans, "TotalCharges"] = np.round(
            cleaned_df.loc[other_nans, "tenure"]
            * cleaned_df.loc[other_nans, "MonthlyCharges"],
            2,
        )

    # 3. Clean Categorical Whitespaces
    # Remove leading/trailing spaces from string values in all categorical columns
    string_cols = cleaned_df.select_dtypes(include=["object"]).columns
    for col in string_cols:
        cleaned_df[col] = cleaned_df[col].astype(str).str.strip()

    # 4. Standardize Boolean representation mapping
    # Convert 'No internet service' or 'No phone service' in dependent columns
    # to standard 'No' indicators for simplified logic downstream
    cols_to_standardize = [
        "MultipleLines",
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies",
    ]

    for col in cols_to_standardize:
        if col in cleaned_df.columns:
            cleaned_df[col] = cleaned_df[col].replace(
                {
                    "No internet service": "No",
                    "No phone service": "No",
                }
            )

    print(f"Data cleaning complete. Output records shape: {cleaned_df.shape}")
    return cleaned_df


if __name__ == "__main__":
    # Example execution for unit-testing the cleaning module
    try:
        raw_data = pd.read_csv(
            "../data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv"
        )
        test_cleaned = clean_telecom_data(raw_data)
        print("Test Run validation counts:")
        print(test_cleaned.isnull().sum())
    except FileNotFoundError:
        print(
            "Raw CSV file not found. Place file in '../data/raw/' to run standalone."
        )