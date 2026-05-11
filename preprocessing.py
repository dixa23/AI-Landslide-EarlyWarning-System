# preprocessing.py

"""
AI-Based Landslide Early Warning System
--------------------------------------

This module preprocesses raw sensor data collected
from an open-pit coal mine monitoring system.

Why preprocessing is important:
-------------------------------

Mining environments are noisy and unpredictable.

Sensors may produce:
- Missing values due to communication failure
- Sudden spikes due to equipment interference
- Noisy readings caused by blasting operations
- Extreme outliers from faulty sensors

Poor-quality data can generate false landslide alerts
or miss dangerous slope instability conditions.

This preprocessing pipeline helps improve:
- Monitoring accuracy
- Reliability of warning systems
- Stability of AI/risk prediction models
"""

import pandas as pd
import numpy as np


def preprocess_data(df):
    """
    Cleans and preprocesses mine sensor data.

    Steps:
    ------
    1. Handle missing values
    2. Remove extreme outliers
    3. Smooth noisy readings
    4. Normalize values (0–1)

    Parameters:
    -----------
    df : pandas.DataFrame

    Returns:
    --------
    pandas.DataFrame
    """

    # Create copy to avoid modifying original data
    processed_df = df.copy()

    # ---------------------------------------------------------
    # 1. HANDLE MISSING VALUES
    # ---------------------------------------------------------
    # In mining environments, sensors may temporarily fail
    # due to dust, moisture, or communication problems.
    # Forward-fill maintains continuity in monitoring.
    # ---------------------------------------------------------

    processed_df = processed_df.fillna(method="ffill")

    # If first rows are still empty
    processed_df = processed_df.fillna(method="bfill")

    # ---------------------------------------------------------
    # NUMERIC COLUMNS
    # ---------------------------------------------------------

    sensor_columns = [
        "rainfall_mm",
        "soil_moisture_percent",
        "slope_tilt_degree",
        "ground_vibration"
    ]

    # ---------------------------------------------------------
    # 2. REMOVE EXTREME OUTLIERS
    # ---------------------------------------------------------
    # Faulty mine sensors may produce unrealistic values.
    # Example:
    # - Tilt suddenly jumping to 500 degrees
    # - Rainfall becoming negative
    #
    # Outlier removal prevents false evacuation alerts.
    # ---------------------------------------------------------

    for col in sensor_columns:

        Q1 = processed_df[col].quantile(0.25)
        Q3 = processed_df[col].quantile(0.75)

        IQR = Q3 - Q1

        lower_bound = Q1 - (1.5 * IQR)
        upper_bound = Q3 + (1.5 * IQR)

        processed_df[col] = np.where(
            processed_df[col] < lower_bound,
            lower_bound,
            processed_df[col]
        )

        processed_df[col] = np.where(
            processed_df[col] > upper_bound,
            upper_bound,
            processed_df[col]
        )

    # ---------------------------------------------------------
    # 3. SMOOTH SENSOR NOISE
    # ---------------------------------------------------------
    # Mining machinery and blasting create vibration noise.
    #
    # Moving average smooths fluctuations and reveals
    # actual slope behavior trends.
    # ---------------------------------------------------------

    for col in sensor_columns:

        processed_df[col] = (
            processed_df[col]
            .rolling(window=3, min_periods=1)
            .mean()
        )

    # ---------------------------------------------------------
    # 4. NORMALIZATION (0–1)
    # ---------------------------------------------------------
    # Different sensors use different scales:
    # Rainfall → 0–120 mm
    # Tilt → 0–30 degrees
    #
    # Normalization helps AI/risk systems compare
    # parameters fairly.
    # ---------------------------------------------------------

    for col in sensor_columns:

        min_val = processed_df[col].min()
        max_val = processed_df[col].max()

        processed_df[col] = (
            (processed_df[col] - min_val)
            / (max_val - min_val)
        )

    return processed_df


# ---------------------------------------------------------
# TESTING
# ---------------------------------------------------------

if __name__ == "__main__":

    from data_simulator import generate_mine_data

    # Generate raw sensor data
    raw_df = generate_mine_data(samples=50)

    print("\nRAW DATA:\n")
    print(raw_df.head())

    # Preprocess data
    cleaned_df = preprocess_data(raw_df)

    print("\nCLEANED DATA:\n")
    print(cleaned_df.head())