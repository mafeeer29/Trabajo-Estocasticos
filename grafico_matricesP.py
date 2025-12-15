import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

input_dir = "markov_por_departamento"
output_dir = "graficos_markov"
os.makedirs(output_dir, exist_ok=True)

sns.set_theme(style="white")

for depto in os.listdir(input_dir):

    depto_path = os.path.join(input_dir, depto)
    matriz_path = os.path.join(depto_path, "matriz_transicion.csv")

    # Verificar que exista la matriz
    if not os.path.isfile(matriz_path):
        continue

    # Cargar matriz
    P = pd.read_csv(matriz_path, index_col=0)

    # Tamaño IEEE (1 columna)
    plt.figure(figsize=(3.4, 3.0))

    ax = sns.heatmap(
        P,
        annot=True,
        fmt=".2f",
        cmap="Blues",
        linewidths=0.5,
        linecolor="white",
        cbar_kws={"label": "Probabilidad"},
        annot_kws={"size": 5}
    )

    # Ajustar tamaño de los números de la colorbar
    cbar = ax.collections[0].colorbar
    cbar.ax.tick_params(labelsize=5 ,
    length=2,      # largo de la línea
    width=0.3)      # grosor
    
    cbar.set_label("Probabilidad", fontsize=6)

    ax.set_title(f"Matriz de transición – {depto}", fontsize=9)
    ax.set_xlabel("Estado siguiente", fontsize=6)
    ax.set_ylabel("Estado actual", fontsize=6)

    plt.xticks(rotation=90, ha="right", fontsize=6)
    plt.yticks(rotation=0, fontsize=6)

    plt.tight_layout()
    plt.savefig(
        os.path.join(output_dir, f"heatmap_{depto}.png"),
        dpi=300
    )
    plt.close()

    print(f"✔ Heatmap generado para {depto}")

print("\n✅ Todos los heatmaps fueron generados correctamente.")
