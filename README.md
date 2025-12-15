# Análisis de Evolución de Tecnologías de Acceso a Internet Fijo

Este repositorio contiene el código y los datos utilizados para el análisis de la evolución de las tecnologías de acceso a Internet fijo en Perú, considerando diversos departamentos y aplicando técnicas probabilísticas y estocásticas como cadenas de Markov, teoría de colas y análisis de procesos estocásticos.

## Descripción del proyecto

El objetivo del proyecto es modelar y evaluar la evolución de las tecnologías de acceso a Internet fijo en diferentes regiones del país, considerando factores como densidad poblacional, nivel de urbanización e infraestructura disponible. El análisis se centra en cinco departamentos representativos:

- **Lima**: Principal núcleo urbano con alta densidad poblacional y elevada infraestructura.  
- **Arequipa y Cusco**: Entornos urbanos y semiurbanos, casos intermedios.  
- **Loreto y Amazonas**: Regiones con limitaciones geográficas y menor densidad poblacional.  

Se busca identificar patrones de estabilidad tecnológica, probabilidades de transición hacia tecnologías más avanzadas (como fibra óptica) y la relación entre la demanda y la capacidad del servicio.

## Metodología

1. **Modelo de Cadenas de Markov**
   - Construcción de series temporales discretas de la tecnología dominante por departamento.
   - Definición del espacio de estados: Dial-Up, xDSL, Cablemodem, Wimax, Fibra Óptica y Otras Tecnologías.
   - Estimación de matrices de transición y distribución estacionaria (\(\pi\)).
   - Visualización mediante mapas de calor y cálculo de probabilidades de migración hacia fibra óptica.

2. **Teoría de Colas (M/M/1)**
   - Modelamiento de la relación entre la demanda de conexiones y la capacidad del sistema.
   - Cálculo de métricas de desempeño: número promedio de conexiones, tiempo en cola y tiempo en el sistema.
   - Evaluación de la estabilidad del servicio mediante el factor de utilización (\(\rho = \lambda / \mu\)).

3. **Análisis de Procesos Estocásticos**
   - Modelamiento del crecimiento del número de conexiones como un proceso discreto en el tiempo.
   - Cálculo de media, varianza y función de autocorrelación para evaluar dependencia temporal y estacionariedad.


