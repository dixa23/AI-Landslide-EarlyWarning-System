# risk_engine.py

"""
AI-Based Landslide Early Warning System
--------------------------------------

This module evaluates slope stability conditions
inside an open-pit coal mine and generates
risk warnings for worker safety.

Purpose:
--------
To detect dangerous slope conditions early and
help prevent landslides, equipment damage,
and worker casualties.

The system uses rule-based logic inspired by
real mining safety monitoring practices.

Parameters Used:
----------------
1. Rainfall (mm)
   Heavy rainfall increases water infiltration
   and weakens mine slopes.

2. Soil Moisture (%)
   Saturated soil loses shear strength and
   becomes unstable.

3. Slope Tilt (degrees)
   Most critical landslide indicator.
   Increasing tilt may indicate slope movement.

4. Ground Vibration (0–10)
   High vibration may result from:
   - Blasting
   - Heavy machinery
   - Rock instability
"""

import pandas as pd


def calculate_risk(row):
    """
    Calculates risk level for one sensor reading.

    Parameters:
    -----------
    row : pandas.Series

    Returns:
    --------
    str
        Risk Level
    """

    rainfall = row["rainfall_mm"]
    moisture = row["soil_moisture_percent"]
    tilt = row["slope_tilt_degree"]
    vibration = row["ground_vibration"]

    # ---------------------------------------------------------
    # SAFE CONDITION
    # ---------------------------------------------------------
    # Conditions:
    # - Low rainfall
    # - Stable slope
    # - Normal machine vibration
    #
    # Interpretation:
    # Slope is stable and safe for mining operations.
    # ---------------------------------------------------------

    if (
        rainfall < 30 and
        moisture < 45 and
        tilt < 8 and
        vibration < 4
    ):

        return "Safe"

    # ---------------------------------------------------------
    # WATCH CONDITION
    # ---------------------------------------------------------
    # Conditions:
    # - Moderate rainfall
    # - Slight vibration increase
    # - Early slope movement
    #
    # Interpretation:
    # Conditions should be monitored closely.
    # Early warning stage before instability.
    # ---------------------------------------------------------

    elif (
        rainfall < 60 and
        moisture < 65 and
        tilt < 15 and
        vibration < 6
    ):

        return "Watch"

    # ---------------------------------------------------------
    # WARNING CONDITION
    # ---------------------------------------------------------
    # Conditions:
    # - High rainfall
    # - High soil moisture
    # - Increasing slope movement
    #
    # Interpretation:
    # Slope instability becoming dangerous.
    # Workers should prepare for evacuation.
    # ---------------------------------------------------------

    elif (
        rainfall < 90 and
        moisture < 85 and
        tilt < 22 and
        vibration < 8
    ):

        return "Warning"

    # ---------------------------------------------------------
    # EVACUATE CONDITION
    # ---------------------------------------------------------
    # Conditions:
    # - Extreme rainfall
    # - Saturated soil
    # - Significant slope displacement
    # - Strong vibration spike
    #
    # Interpretation:
    # High probability of landslide.
    # Immediate evacuation required.
    # ---------------------------------------------------------

    else:

        return "Evacuate"


def generate_risk_report(df):
    """
    Applies risk classification to entire dataset.

    Parameters:
    -----------
    df : pandas.DataFrame

    Returns:
    --------
    pandas.DataFrame
    """

    risk_df = df.copy()

    risk_df["risk_level"] = risk_df.apply(
        calculate_risk,
        axis=1
    )

    return risk_df


# ---------------------------------------------------------
# TESTING
# ---------------------------------------------------------

if __name__ == "__main__":

    from data_simulator import generate_mine_data

    # Generate simulated mine data
    mine_data = generate_mine_data(samples=50)

    # Generate risk report
    report = generate_risk_report(mine_data)

    print("\nRISK REPORT:\n")

    print(report[
        [
            "timestamp",
            "rainfall_mm",
            "soil_moisture_percent",
            "slope_tilt_degree",
            "ground_vibration",
            "risk_level"
        ]
    ].head(20))