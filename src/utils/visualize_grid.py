import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.colors as colors # Import crucial para escalas
import seaborn as sns
import os

def plot_solar_heatmap_refined():
    print("🎨 Generating Refined Heatmap (Logarithmic Scale)...")
    if not os.path.exists('docs'): os.makedirs('docs')
    
    df = pd.read_csv('data/solar_potential_map.csv')

    plt.figure(figsize=(12, 10))
    
    # Usamos LogNorm para que a variação de 10 a 7000 seja visível
    scatter = plt.scatter(
        df['coord_x'], 
        df['coord_y'], 
        c=df['estimated_daily_gen_kwh'], 
        norm=colors.LogNorm(vmin=df['estimated_daily_gen_kwh'].min(), 
                            vmax=df['estimated_daily_gen_kwh'].max()),
        cmap='YlOrRd', 
        s=2, # Diminuímos o tamanho para ver a densidade das casas
        alpha=0.4
    )
    
    plt.colorbar(scatter, label='Daily Generation (kWh) - LOG SCALE')
    plt.title('FicticionLand Solar Map: The Truth Revealed\n(Logarithmic Scale showing Residential + Industrial)')
    plt.xlabel('West-East (km)')
    plt.ylabel('South-North (km)')
    
    plt.savefig('docs/solar_heatmap_refined.png')
    print("✅ Refined Heatmap saved to docs/solar_heatmap_refined.png")
    # plt.show()

if __name__ == "__main__":
    plot_solar_heatmap_refined()