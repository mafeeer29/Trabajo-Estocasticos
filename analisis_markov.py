import pandas as pd
import numpy as np
import os

df = pd.read_csv("datos_limpios_markov.csv", parse_dates=['Mes'])

estados = [
    'Dial-Up Fijo',
    'xDSL',
    'Cablemodem',
    'Wimax',
    'Fibra Óptica',
    'Otras Tecnologías'
]

agg = (
    df.groupby(['Departamento', 'Mes', 'Tecnologia'], as_index=False)
      .agg({'Conexiones': 'sum'})
)

total_mes = agg.groupby(['Departamento', 'Mes'])['Conexiones'].transform('sum')
agg['p'] = agg['Conexiones'] / total_mes

state_vectors = (
    agg.pivot_table(
        index=['Departamento', 'Mes'],
        columns='Tecnologia',
        values='p',
        fill_value=0
    )
    .reindex(columns=estados, fill_value=0)
    .sort_index()
)

def construir_matriz_markov(states_df):
    n = states_df.shape[1]
    P = np.zeros((n, n))

    X = states_df.values

    for t in range(len(X) - 1):
        P += np.outer(X[t], X[t + 1])

    # Normalizar filas
    P = np.divide(P, P.sum(axis=1, keepdims=True),
                  where=P.sum(axis=1, keepdims=True) != 0)
    return P

def distribucion_estacionaria(P, tol=1e-8, max_iter=10000):
    pi = np.ones(P.shape[0]) / P.shape[0]

    for _ in range(max_iter):
        pi_nueva = pi @ P
        if np.linalg.norm(pi_nueva - pi) < tol:
            return pi_nueva
        pi = pi_nueva

    return pi

resultados = {}

for depto in state_vectors.index.get_level_values(0).unique():
    estados_depto = state_vectors.loc[depto]
    P = construir_matriz_markov(estados_depto)
    pi = distribucion_estacionaria(P)
    resultados[depto] = pi

for depto, pi in resultados.items():
    print(f"\nDistribución estacionaria – {depto}")
    for e, v in zip(estados, pi):
        print(f"{e:25s}: {v:.3f}")



# ================== Carpeta raíz ==================
output_dir = "markov_por_departamento"
os.makedirs(output_dir, exist_ok=True)

# ================== Guardar resultados ==================
for depto in state_vectors.index.get_level_values(0).unique():

    estados_depto = state_vectors.loc[depto]

    # Matriz de transición
    P = construir_matriz_markov(estados_depto)

    # Distribución estacionaria
    pi = distribucion_estacionaria(P)

    # Crear carpeta del departamento
    depto_dir = os.path.join(output_dir, depto)
    os.makedirs(depto_dir, exist_ok=True)

    # Guardar matriz de transición
    df_P = pd.DataFrame(P, index=estados, columns=estados)
    df_P.to_csv(os.path.join(depto_dir, "matriz_transicion.csv"))

    # Guardar distribución estacionaria
    df_pi = pd.DataFrame({
        'Tecnologia': estados,
        'Probabilidad': pi
    })
    df_pi.to_csv(os.path.join(depto_dir, "pi_estacionaria.csv"), index=False)

    print(f"✔ Resultados guardados para {depto}")
