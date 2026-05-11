# data_simulator.py

"""
AI-Based Landslide Early Warning System
--------------------------------------

This module simulates real-time sensor readings from an
open-pit coal mine slope.

The generated data imitates realistic mining conditions
that may lead to slope instability or landslides.

Parameters Simulated:
---------------------
1. Rainfall (mm)
   - Heavy rainfall increases water infiltration.
   - Excess water weakens slope material and increases landslide risk.

2. Soil Moisture (%)
   - High soil moisture indicates saturated soil.
   - Saturated mine slopes lose shear strength and become unstable.

3. Slope Tilt (degrees)
   - Most critical landslide indicator.
   - Increasing tilt/displacement may indicate slope movement.

4. Ground Vibration (0–10)
   - Caused by mining equipment, blasting, or slope instability.
   - Sudden spikes may indicate dangerous conditions.

Scenarios Simulated:
--------------------
1. Normal Mining Condition
2. Risk Scenario
3. Dangerous Scenario
"""

import pandas as pd
import numpy as np


def generate_mine_data(
    samples=100,
    export_csv=False,
    filename="mine_sensor_data.csv"
):
    """
    Generates simulated coal mine landslide monitoring data.

    Parameters:
    -----------
    samples : int
        Number of sensor readings to generate.

    export_csv : bool
        If True, exports generated data to CSV.

    filename : str
        Name of CSV output file.

    Returns:
    --------
    pandas.DataFrame
    """

    np.random.seed(42)

    timestamps = pd.date_range(
        start="2026-01-01 08:00:00",
        periods=samples,
        freq="min"
    )

    rainfall = []
    soil_moisture = []
    slope_tilt = []
    ground_vibration = []
    scenario = []

    for i in range(samples):

        # -------------------------------------------------
        # NORMAL MINING CONDITION
        # -------------------------------------------------
        if i < samples * 0.5:

            # Light rainfall
            rain = np.random.uniform(0, 40)

            # Stable moisture
            moisture = np.random.uniform(20, 50)

            # Stable slope
            tilt = np.random.uniform(2, 8)

            # Machinery vibration
            vibration = np.random.uniform(2, 5)

            condition = "Normal"

        # -------------------------------------------------
        # RISK SCENARIO
        # -------------------------------------------------
        elif i < samples * 0.8:

            # Continuous rainfall increasing over time
            rain = np.random.uniform(40, 90)

            # Soil gradually becoming saturated
            moisture = np.random.uniform(50, 80)

            # Gradual slope movement
            tilt = np.random.uniform(8, 18)

            # Occasional vibration spikes
            vibration = np.random.uniform(4, 8)

            condition = "Risk"

        # -------------------------------------------------
        # DANGEROUS SCENARIO
        # -------------------------------------------------
        else:

            # Heavy rainfall
            rain = np.random.uniform(90, 120)

            # Nearly saturated slope
            moisture = np.random.uniform(80, 100)

            # Rapid slope displacement
            tilt = np.random.uniform(18, 30)

            # Strong instability/blasting vibration
            vibration = np.random.uniform(7, 10)

            condition = "Danger"

        rainfall.append(round(rain, 2))
        soil_moisture.append(round(moisture, 2))
        slope_tilt.append(round(tilt, 2))
        ground_vibration.append(round(vibration, 2))
        scenario.append(condition)

    # Create DataFrame
    df = pd.DataFrame({
        "timestamp": timestamps,
        "rainfall_mm": rainfall,
        "soil_moisture_percent": soil_moisture,
        "slope_tilt_degree": slope_tilt,
        "ground_vibration": ground_vibration,
        "scenario": scenario
    })

    # Export CSV if enabled
    if export_csv:
        df.to_csv(filename, index=False)
        print(f"\nCSV file exported successfully: {filename}")

    return df


# ---------------------------------------------------------
# TESTING
# ---------------------------------------------------------
if __name__ == "__main__":

    mine_data = generate_mine_data(
        samples=120,
        export_csv=True
    )

    print("\nGenerated Mine Sensor Data:\n")
    print(mine_data.head())

    print("\nLast 10 Readings:\n")
    print(mine_data.tail(10))