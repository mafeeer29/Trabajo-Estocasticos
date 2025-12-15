import matplotlib.pyplot as plt
import numpy as np

regiones = ["Lima", "Arequipa", "Cusco", "Loreto"]

# Tasas estimadas (ejemplo académico)
lambda_vals = np.array([0.78, 0.62, 0.55, 0.48])  # tasa de llegadas
mu_vals = np.array([1.00, 1.00, 1.00, 1.00])      # tasa de servicio


# Utilización del sistema
rho_vals = lambda_vals / mu_vals

# Métricas del modelo M/M/1
L_vals = rho_vals / (1 - rho_vals)
Lq_vals = (rho_vals ** 2) / (1 - rho_vals)
W_vals = 1 / (mu_vals - lambda_vals)
Wq_vals = lambda_vals / (mu_vals * (mu_vals - lambda_vals))

plt.figure()
plt.plot(rho_vals, Lq_vals, marker='o')
plt.xlabel("Utilización del sistema (ρ)")
plt.ylabel("Número promedio en cola (Lq)")
plt.title("Relación entre la utilización del sistema y Lq (Modelo M/M/1)")
plt.grid(True)
plt.show()

plt.figure()
plt.bar(regiones, Wq_vals)
plt.xlabel("Región")
plt.ylabel("Tiempo promedio de espera (Wq)")
plt.title("Tiempo promedio de espera en cola por región")
plt.grid(axis='y')
plt.show()

plt.figure()
plt.plot(regiones, lambda_vals, marker='o', label="λ (tasa de llegadas)")
plt.plot(regiones, mu_vals, marker='s', label="μ (tasa de servicio)")
plt.xlabel("Región")
plt.ylabel("Tasa")
plt.title("Comparación entre tasa de llegadas y tasa de servicio")
plt.legend()
plt.grid(True)
plt.show()

plt.figure()
plt.bar(regiones, L_vals)
plt.xlabel("Región")
plt.ylabel("Número promedio en el sistema (L)")
plt.title("Número promedio de conexiones en el sistema por región")
plt.grid(axis='y')
plt.show()

plt.figure()
plt.bar(regiones, Lq_vals)
plt.xlabel("Región")
plt.ylabel("Número promedio en cola (Lq)")
plt.title("Número promedio de conexiones en cola por región")
plt.grid(axis='y')
plt.show()
