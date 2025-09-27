import matplotlib.pyplot as plt

# Datos históricos (en miles de habitantes)
datos = {
    "Bogotá": [7830, 7900, 7970, 8050, 8120],
    "Antioquia": [6420, 6480, 6535, 6590, 6645],
    "Valle del Cauca": [4840, 4900, 4955, 5020, 5090]
}
años_historicos = [2018, 2019, 2020, 2021, 2022]

# Función para calcular tasa de crecimiento compuesto
def calcular_tasa_crecimiento(p_inicial, p_final, n):
    return (p_final / p_inicial) ** (1 / n) - 1

# Proyección de población para los próximos 5 años
def proyectar_poblacion(p_actual, tasa, años):
    proyeccion = []
    for i in range(1, años + 1):
        p_actual *= (1 + tasa)
        proyeccion.append(round(p_actual, 2))
    return proyeccion

# Cálculo de tasas y proyecciones
proyecciones = {}
años_futuros = [2023, 2024, 2025, 2026, 2027]

for region, poblacion in datos.items():
    tasa = calcular_tasa_crecimiento(poblacion[0], poblacion[-1], len(poblacion) - 1)
    proyecciones[region] = proyectar_poblacion(poblacion[-1], tasa, 5)
    print(f"{region} - Tasa de crecimiento anual: {tasa:.4f}")

# Visualización con matplotlib
plt.figure(figsize=(10, 6))
for region in datos:
    plt.plot(años_historicos, datos[region], marker='o', label=f"{region} (Histórico)")
    plt.plot(años_futuros, proyecciones[region], marker='x', linestyle='--', label=f"{region} (Proyección)")

plt.title("Proyección de Población por Departamento (2018–2027)")
plt.xlabel("Año")
plt.ylabel("Población (miles de habitantes)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()