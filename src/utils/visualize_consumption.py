import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import os

def plot_bimodal_v3():
    print("🎨 Gerando Mapa Bimodal Customizado (Violeta-Azul | Verde | Amarelo-Vermelho)...")
    
    # Carregando os dados
    df_telemetry = pd.read_csv('data/telemetry_daily_summary.csv')
    df_units = pd.read_csv('data/ficticionland_units.csv')
    df = pd.merge(df_telemetry, df_units[['uc_id', 'coord_x', 'coord_y']], on='uc_id')

    plt.figure(figsize=(14, 10))

    # Criando o Colormap Customizado
    # Definimos as cores para as duas faixas
    colors_list = [
        (0.0, "darkviolet"), # Início do Residencial
        (0.45, "royalblue"), # Fim do Residencial
        (0.5, "lime"),       # O VERDE como linha de corte (10^2)
        (0.55, "yellow"),    # Início do Industrial/Alto
        (1.0, "red")         # O topo do consumo
    ]
    custom_cmap = mcolors.LinearSegmentedColormap.from_list("VoltChaos", colors_list)

    # 3. PLOT COM LOGNORM
    # Forçamos o centro da escala (0.5) a ser o seu 100 kWh (10^2)
    # Para isso, usamos o vmin e vmax simétricos em escala log ou ajustamos o clip
    scatter = plt.scatter(
        df['coord_x'], 
        df['coord_y'], 
        c=df['total_daily_kwh'], 
        norm=mcolors.LogNorm(vmin=1, vmax=10000), # Ajustado para destacar a transição
        cmap=custom_cmap, 
        s=0.4, 
        alpha=1.0, 
        edgecolors='none'
    )

    # Customizando a Colorbar para mostrar os dois mundos
    cbar = plt.colorbar(scatter, label='Daily Consumption (kWh)')
    cbar.set_ticks([1, 10, 100, 1000, 10000])
    cbar.set_ticklabels(['1 (Vazio)', '10 (Casa)', '100 (LIMITE)', '1000 (Indústria)', '10000+'])

    plt.title('FicticionLand Bimodal Load Distribution\nViolet/Blue (Residential) | Lime (Transition) | Yellow/Red (Heavy Load)')
    plt.xlabel('Eixo Oeste-Leste (km)')
    plt.ylabel('Eixo Sul-Norte (km)')
    
    # Fundo levemente cinza ajuda a ver os pontos claros
    plt.gca().set_facecolor('#f0f0f0')

    output_file = 'docs/consumption_bimodal_v3.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"✅ Sucesso! O 'Mapa de Guerra' foi salvo em: {output_file}")

if __name__ == "__main__":
    plot_bimodal_v3()