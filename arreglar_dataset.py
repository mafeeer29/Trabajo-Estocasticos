import pandas as pd


# 1. Cargar Excel (encabezado real en la fila 4 -> header=3)

path = r"CONEXIONES DE INTERNET FIJO 2025.xlsx"
df = pd.read_excel(path, header=3)

# 2. Eliminar columnas vacías tipo 'Unnamed'

df = df.loc[:, ~df.columns.astype(str).str.startswith('Unnamed')]


# 3. Normalizar nombres de columnas

df.columns = df.columns.str.strip()

print("Columnas disponibles:", list(df.columns))

# 4. Eliminar filas incompletas clave

# Estas columnas son esenciales para Markov
cols_clave = ['Mes', 'Departamento', 'Tecnologia', 'Conexiones']
df = df.dropna(subset=cols_clave)


# 5. Parsear columna Mes (robusto)

df['Mes'] = pd.to_datetime(df['Mes'], errors='coerce')

# Eliminar filas donde la fecha no pudo convertirse
df = df.dropna(subset=['Mes'])

print("Rango temporal:", df['Mes'].min(), "a", df['Mes'].max())


# 6. Asegurar que Conexiones sea numérico

df['Conexiones'] = pd.to_numeric(df['Conexiones'], errors='coerce')
df = df.dropna(subset=['Conexiones'])

# Eliminar conexiones negativas o cero (si aplica)
df = df[df['Conexiones'] > 0]


# 7. Normalizar nombres de tecnologías (sin imponer categorías)

df['Tecnologia'] = (
    df['Tecnologia']
    .astype(str)
    .str.strip()
)


# 8. Verificación final del Paso 1

print("\nTecnologías encontradas en el Excel:")
print(sorted(df['Tecnologia'].unique()))


# 9. Limpiar nombres de tecnologías (quitar numeración)

df['Tecnologia'] = (
    df['Tecnologia']
    .str.replace(r'^\d+\)\s*', '', regex=True)
    .str.strip()
)


print("\nTecnologías normalizadas:")
print(sorted(df['Tecnologia'].unique()))

print("\nNúmero de registros limpios:", len(df))
print("Departamentos:", df['Departamento'].nunique())
print("Meses:", df['Mes'].nunique())


# 10. Guardar datos limpios para Markov

df.to_csv("datos_limpios_markov.csv", index=False)

print("\n✔ Archivo 'datos_limpios_markov.csv' guardado correctamente")
