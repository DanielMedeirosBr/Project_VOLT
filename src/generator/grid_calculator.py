import pandas as pd
import numpy as np
import os

"""
PROJECT VOLT - Grid Infrastructure & CAPEX Analysis (Refined Version)
Part of the Data Intelligence & BI Post-Graduation Project.

VERSION 2.0 NOTES:
- Switched from 'Star Topology' to 'Shared Feeder Logic'.
- Added SHARING_FACTOR: High-voltage feeders are shared by multiple UCs.
- Added LAST_MILE_CONNECTION: Represents the dedicated final drop to the consumer.
"""

def calculate_grid_infrastructure():
    print(" Starting Refined Grid Infrastructure Analysis...")

    # Path Configuration
    input_file = 'data/ficticionland_units.csv'
    output_file = 'data/grid_infrastructure_summary.csv'

    if not os.path.exists(input_file):
        print(f" Error: {input_file} not found. Please run 'city_builder.py' first.")
        return

    # Loading the 300,000 records
    df = pd.read_csv(input_file)

    # 1. ENGINEERING CONSTANTS
    SUB_ALFA_COORDS = (2.5, 2.5)
    
    # SHARING_FACTOR: On average, 60 residential units share the same main feeder path.
    # Industrial units have lower sharing (more dedicated infrastructure).
    SHARING_FACTOR_RES = 60
    SHARING_FACTOR_COM = 15
    SHARING_FACTOR_IND = 2  # Almost dedicated lines for heavy industry

    # LAST_MILE_KM: The average distance from the street transformer to the house meter.
    # 0.05 = 50 meters of dedicated cable.
    LAST_MILE_KM = 0.05 

    print("--- Calculating Scaled Grid Requirements (Shared Topology) ---")

    # 2. DISTANCE TO SUBSTATION (MANHATTAN)
    # We calculate the base distance to the substation first.
    base_dist = (
        (df['coord_x'] - SUB_ALFA_COORDS[0]).abs() + 
        (df['coord_y'] - SUB_ALFA_COORDS[1]).abs()
    ) * 1.15

    # 3. TOPOLOGY OPTIMIZATION LOGIC
    # We apply the sharing factor based on the consumer type to avoid the "Star Topology" error.
    # Total Cable per UC = (Distance to Sub / Sharing Factor) + Last Mile Drop
    
    sharing_conditions = [
        (df['type'] == 'Industrial'),
        (df['type'] == 'Commercial'),
        (df['type'] == 'Residential')
    ]
    sharing_values = [SHARING_FACTOR_IND, SHARING_FACTOR_COM, SHARING_FACTOR_RES]
    
    df['sharing_ratio'] = np.select(sharing_conditions, sharing_values)
    
    # THE REFINED FORMULA
    df['dist_to_sub_km'] = (base_dist / df['sharing_ratio']) + LAST_MILE_KM

    # 4. CAPEX ESTIMATION
    # Refined costs per KM considering shared infrastructure and specialized assets.
    cost_conditions = [
        (df['type'] == 'Industrial'),
        (df['type'] == 'Commercial'),
        (df['type'] == 'Residential')
    ]
    cost_per_km = [45000, 12000, 5000]
    
    df['connection_cost_usd'] = df['dist_to_sub_km'] * np.select(cost_conditions, cost_per_km)

    # 5. DATA EXPORT & SUMMARY
    df.to_csv(output_file, index=False)
    
    total_capex = df['connection_cost_usd'].sum()
    total_cables_km = df['dist_to_sub_km'].sum()

    print(f" Analysis Complete (Topology V2.0)!")
    print(f"Total Grid Extension: {total_cables_km:,.2f} km")
    print(f"Total Estimated CAPEX: ${total_capex:,.2f}")
    print(f"File Saved: {output_file}")

if __name__ == "__main__":
    calculate_grid_infrastructure()