import pandas as pd
import numpy as np
import os

"""
PROJECT VOLT - Telemetry Generator (V3.0 - High Chaos Edition)
Mantendo o nome original para não quebrar a estrutura do projeto.
"""

def generate_telemetry():
    print("🔥 Injecting High-Variance Chaos into FicticionLand...")
    
    input_file = 'data/grid_infrastructure_summary.csv'
    output_file = 'data/telemetry_daily_summary.csv'

    if not os.path.exists(input_file):
        print(f"❌ Error: {input_file} not found.")
        return

    df = pd.read_csv(input_file)

    # 1. BASE LOAD
    base_map = {'Industrial': 2500, 'Commercial': 200, 'Residential': 15}
    df['base_load'] = df['type'].map(base_map)

    # 2. THE BRUTAL RANDOMIZER (Sigma 1.2)
    # Aqui criamos a diferença de 300% a 500% entre vizinhos.
    # A distribuição Log-Normal com sigma alto cria 'outliers' reais.
    df['individual_factor'] = np.random.lognormal(mean=0, sigma=1.2, size=len(df))

    # 3. FINAL CALCULATION
    df['total_daily_kwh'] = df['base_load'] * df['individual_factor']
    
    # Perda técnica mais agressiva para refletir o estresse na rede
    df['daily_loss_kwh'] = (df['total_daily_kwh'] * 0.08) + (df['dist_to_sub_km'] * 0.1)

    # 4. EXPORT
    df[['uc_id', 'total_daily_kwh', 'daily_loss_kwh']].to_csv(output_file, index=False)
    
    # MÉTRICAS DE AUDITORIA
    total_mwh = df['total_daily_kwh'].sum() / 1000
    print(f"--- Telemetry Audit ---")
    print(f"📊 New Total Consumption: {total_mwh:,.2f} MWh/day")
    print(f"⚠️ Warning: High variance may cause local grid bottlenecks.")
    print(f"✅ Data exported to {output_file}")

if __name__ == "__main__":
    generate_telemetry()