import os
import pandas as pd

input_dir = "markov_por_departamento"
output_dir = "resultados_migracion_fibra"
os.makedirs(output_dir, exist_ok=True)

for depto in os.listdir(input_dir):

    depto_path = os.path.join(input_dir, depto)
    matriz_path = os.path.join(depto_path, "matriz_transicion.csv")

    if not os.path.isfile(matriz_path):
        continue

    # Leer matriz
    P = pd.read_csv(matriz_path, index_col=0)

    # Extraer probabilidades hacia Fibra Óptica
    migracion_fibra = P["Fibra Óptica"].drop("Fibra Óptica")

    # Guardar resultados
    migracion_fibra_df = migracion_fibra.reset_index()
    migracion_fibra_df.columns = ["Tecnologia_origen", "Probabilidad_migracion_fibra"]

    migracion_fibra_df.to_csv(
        os.path.join(output_dir, f"migracion_fibra_{depto}.csv"),
        index=False
    )

    print(f"✔ Migración a fibra calculada para {depto}")
