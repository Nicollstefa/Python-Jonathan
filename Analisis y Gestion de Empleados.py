
def registrar_empleados():
    equipo = []
    print("Registro de desempeño semanal de empleados")
    for empleado in range(3):
        print(f"Empleado {empleado +1}:")
        nombre = input("Nombre del empleado: ").strip()
        try:
            calidad = float(input("Indicador de calidad (0-10): "))
            puntualidad = float(input("Indicador de puntualidad (0-10): "))
            colaboracion = float(input("Indicador de colaboración (0-10): "))
            eficiencia = float(input("Indicador de eficiencia (0-10): "))
            desempeno = (calidad, puntualidad, colaboracion, eficiencia)
            empleado = {
                "nombre": nombre,
                "desempeno": desempeno
            }
            equipo.append(empleado)
        except ValueError:
            print("Entrada inválida. Debes ingresar números válidos.")
            return []
    return equipo

def calcular_promedio(desempeno):
    return sum(desempeno) / len(desempeno)

def clasificar_desempeno(promedio):
    if promedio >= 8.5:
        return "Sobresaliente"
    elif promedio < 5:
        return "Bajo"
    else:
        return "Aceptable"

def generar_reporte(equipo):
    print("Reporte Final de Desempeño")
    print("----------------------------------------")
    for empleado in equipo:
        promedio = calcular_promedio(empleado["desempeno"])
        estado = clasificar_desempeno(promedio)
        print(f"Nombre: {empleado['nombre']}")
        print(f"Promedio de desempeño: {promedio:.2f}")
        print(f"Estado: {estado}")
        print("----------------------------------------")

equipo_proyecto = registrar_empleados()
if equipo_proyecto:
    generar_reporte(equipo_proyecto)
else:
    print("No se pudo generar el reporte por errores en el registro.")
