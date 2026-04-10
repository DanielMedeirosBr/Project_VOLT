import pandas as pd
import numpy as np
import os

"""
PROJECT VOLT - Solar Irradiation & Generation Heatmap
This script assigns a 'Solar Potential' to each UC based on its location
and simulates the peak generation capacity (kWp).
"""

def generate_solar_potential():
    print(" Simulating Solar Irradiation for FicticionLand...")
    
    input_file = 'data/grid_infrastructure_summary.csv'
    output_file = 'data/solar_potential_map.csv'

    if not os.path.exists(input_file):
        print(" Error: Base data not found.")
        return

    df = pd.read_csv(input_file)

    # 1. GEOGRAPHICAL SOLAR GRADIENT
    # We simulate that the North of the city (higher Y) has 10% more irradiance 
    # due to less cloud cover or terrain elevation (Micro-climate).
    north_bonus = (df['coord_y'] / 20) * 0.10
    
    # Base Irradiation: 5.5 kWh/m2/day (Typical for MG region)
    df['ghi_kwh_m2'] = (5.5 + north_bonus) * np.random.uniform(0.92, 1.08, size=len(df))

    # 2. INSTALLED CAPACITY (kWp) BY TYPE
    # Assigning random PV system sizes based on UC type
    conditions = [
        (df['type'] == 'Industrial'),
        (df['type'] == 'Commercial'),
        (df['type'] == 'Residential')
    ]
    # Industrial: Large Scale | Commercial: Mid Scale | Residential: Micro Scale
    kwp_ranges = [
        np.random.uniform(500, 1500, size=len(df)), # Industrial
        np.random.uniform(30, 100, size=len(df)),   # Commercial
        np.random.uniform(2, 8, size=len(df))       # Residential
    ]
    
    df['installed_kwp'] = np.select(conditions, kwp_ranges)

    # 3. PERFORMANCE RATIO (PR)
    # Efficiency factor (losses in inverter, cables, dirt on panels)
    # Typically around 75% to 80%
    df['performance_ratio'] = np.random.uniform(0.75, 0.82, size=len(df))

    # 4. ESTIMATED DAILY GENERATION (kWh)
    # Formula: E = P_peak * Peak_Sun_Hours * PR
    # Note: GHI (kWh/m2/day) is numerically equal to Peak Sun Hours (h).
    df['estimated_daily_gen_kwh'] = df['installed_kwp'] * df['ghi_kwh_m2'] * df['performance_ratio']

    # 5. EXPORT FOR HEATMAP
    df.to_csv(output_file, index=False)
    
    total_generation = df['estimated_daily_gen_kwh'].sum()
    print(f"--- Solar Audit ---")
    print(f"Total Installed Capacity: {df['installed_kwp'].sum() / 1000:,.2f} MWp")
    print(f"Estimated Daily Generation: {total_generation / 1000:,.2f} MWh")
    print(f" Solar Potential file created: {output_file}")

if __name__ == "__main__":
    generate_solar_potential()