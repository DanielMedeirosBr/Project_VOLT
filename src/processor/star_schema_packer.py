import pandas as pd
import os

"""
PROJECT VOLT - Star Schema Packer
Organizando a bagunça para o Power BI/Fabric.
"""

def pack_star_schema():
    print("📦 Organizando o Data Warehouse (Star Schema)...")
    
    # Caminhos baseados na sua estrutura
    input_dir = 'data'
    output_dir = 'data/dw'
    if not os.path.exists(output_dir): os.makedirs(output_dir)

    # 1. CARREGANDO OS ARQUIVOS (Nomes validados pela sua imagem)
    df_units = pd.read_csv(f'{input_dir}/ficticionland_units.csv')
    df_infra = pd.read_csv(f'{input_dir}/grid_infrastructure_summary.csv')
    df_solar = pd.read_csv(f'{input_dir}/solar_potential_map.csv')
    df_telemetry = pd.read_csv(f'{input_dir}/telemetry_daily_summary.csv')

    # 2. DIM_UNITS (Dados Cadastrais + Técnicos)
    print("  -> Gerando dim_units.csv")
    dim_units = pd.merge(
        df_units[['uc_id', 'type', 'coord_x', 'coord_y']], 
        df_infra[['uc_id', 'dist_to_sub_km']], 
        on='uc_id'
    )
    dim_units.to_csv(f'{output_dir}/dim_units.csv', index=False)

    # 3. FACT_CONSUMPTION (Métricas e Performance)
    print("  -> Gerando fact_consumption.csv")
    # Cruzando Telemetria com Geração Solar para cálculo de balanço
    fact = pd.merge(df_telemetry, df_solar[['uc_id', 'estimated_daily_gen_kwh']], on='uc_id')
    
    # Adicionando a chave de data para o snapshot atual
    fact['date_key'] = '2026-04-10'
    
    # Seleção final de colunas para a Fato
    fact = fact[['date_key', 'uc_id', 'total_daily_kwh', 'daily_loss_kwh', 'estimated_daily_gen_kwh']]
    fact.to_csv(f'{output_dir}/fact_consumption.csv', index=False)

    # 4. DIM_DATE (O coração de qualquer BI)
    print("  -> Gerando dim_date.csv")
    dim_date = pd.DataFrame({
        'date_key': ['2026-04-10'],
        'day': [10],
        'month': [4],
        'year': [2026],
        'day_name': ['Friday'],
        'quarter': ['Q2'],
        'is_weekend': [False]
    })
    dim_date.to_csv(f'{output_dir}/dim_date.csv', index=False)

    print(f"\n✅ Star Schema pronto! Arquivos salvos em {output_dir}")
    print(f"📊 Total de UCs processadas: {len(dim_units):,}")

if __name__ == "__main__":
    pack_star_schema()