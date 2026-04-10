import pandas as pd
import numpy as np
import os

def generate_daily_telemetry_v2():
    print(" Generating Daily Summary with High Variance...")
    
    input_file = 'data/grid_infrastructure_summary.csv'
    output_file = 'data/telemetry_daily_summary.csv'

    df = pd.read_csv(input_file)

    # 1. BASE CONSUMPTION (Central values)
    base_map = {'Industrial': 2500, 'Commercial': 200, 'Residential': 15}
    df['base_load'] = df['type'].map(base_map)

    # 2. INTRODUCING REAL CHAOS: Log-Normal Distribution
    # Isso garante que a maioria esteja na média, mas alguns consumam MUITO mais.
    # Sigma 0.5 cria uma dispersão bem realista para BI.
    df['individual_factor'] = np.random.lognormal(mean=0, sigma=0.5, size=len(df))

    # 3. FINAL CALCULATION
    df['total_daily_kwh'] = df['base_load'] * df['individual_factor']
    
    # Adicionando uma 'Perda Técnica' que também varia com a carga (não só distância)
    df['daily_loss_kwh'] = (df['total_daily_kwh'] * 0.05) + (df['dist_to_sub_km'] * 0.1)

    # Exporting
    df[['uc_id', 'type', 'total_daily_kwh', 'daily_loss_kwh']].to_csv(output_file, index=False)
    print(f" Success! Data is now 'Dirty' and ready for Analysis.")

if __name__ == "__main__":
    generate_daily_telemetry_v2()