
import numpy as np
import matplotlib.pyplot as plt

X = np.array([
    5200000, 5250000, 5300000, 5380000, 5450000, 5530000,
    5600000, 5680000, 5750000, 5830000, 5900000, 5980000
])

n = np.arange(len(X))

plt.figure()
plt.plot(n, X, marker='o')
plt.xlabel("Mes (n)")
plt.ylabel("Número de conexiones")
plt.title("Serie temporal del proceso estocástico X[n]")
plt.grid(True)
plt.show()


media_X = np.mean(X)
varianza_X = np.var(X)

print("Media del proceso:", media_X)
print("Varianza del proceso:", varianza_X)

plt.figure()
plt.plot(n, X, marker='o', label="X[n]")
plt.axhline(media_X, linestyle='--', label="Media")
plt.xlabel("Mes (n)")
plt.ylabel("Número de conexiones")
plt.title("Serie temporal con media del proceso")
plt.legend()
plt.grid(True)
plt.show()

def autocorrelacion(x):
    x = x - np.mean(x)
    r = np.correlate(x, x, mode='full')
    return r[r.size // 2:] / r[r.size // 2]

Rxx = autocorrelacion(X)
lags = np.arange(len(Rxx))

plt.figure()
plt.stem(lags, Rxx)
plt.xlabel("Retardo (k)")
plt.ylabel("R_X[k]")
plt.title("Función de autocorrelación del proceso X[n]")
plt.grid(True)
plt.show()

window_size = 4
var_windows = []

for i in range(len(X) - window_size + 1):
    var_windows.append(np.var(X[i:i + window_size]))

plt.figure()
plt.plot(var_windows, marker='o')
plt.xlabel("Ventana temporal")
plt.ylabel("Varianza")
plt.title("Varianza estimada en ventanas deslizantes")
plt.grid(True)
plt.show()
