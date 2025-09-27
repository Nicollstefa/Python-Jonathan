afirmacion = True
registrar_estudiante = []
mensaje = """
____________________________________________________
|                                                  |
|                MENÚ DE OPCIONES                  | 
|__________________________________________________|
|                                                  |
|    1. Registrar estidiante.                      |
|    2. Listar estudiantes.                        |
|    3. Buscar estudiantes por nombre.             |
|    4. Calcular el promedio de calificaciones.    |
|    5. Salir del sistema.                         |
|__________________________________________________|
"""
while afirmacion:
    print(mensaje)

    opt=int(input("Selecciona una opción: "))

    if opt == 1:
        print("""
Registrar estudiante.
""")
        def registrar():
            nombre_estudiante = input("Ingrese el Nombre del Estudiante: ")
            asignatura = input("Ingrese la Asignatura: ")
            calificacion = float(input("Ingrese la Calificación: "))
        
            diccionario = {
                "nombre": nombre_estudiante,
                "asignatura": asignatura, 
                "calificaion": calificacion}
            
            registrar_estudiante.append(diccionario)
            print(diccionario)
        registrar()
            
    elif opt == 2:
        print("""
Lista de Estudiantes.
""")
        if len(registrar_estudiante) > 0:
            for lista in registrar_estudiante:
                print(lista)
        
        else:
            print ("No se encuentra ningun registro.")
    
    elif opt == 3:
        print("""
Buscar Estidiante por Nombre.
""")
        estudiante = input("Ingresa el nombre del estudiante que deseas buscar: ")
        for estudiantes in registrar_estudiante:
            if estudiantes ["nombre"].strip().lower() == estudiante:
                print("Estudiante encontrado!", estudiantes)
            else:
                print("Estudiante no encontrado.")
                
    elif opt == 4:
        print("""
Calcular Promedio de Calificaciones.
""")
        if registrar_estudiante:
            total = sum(est["calificacion"] for est in registrar_estudiante)
            promedio = total / len(registrar_estudiante)
            print(f"Promedio general del curso: {promedio:.2f}")
        else:
            print("No hay estudiantes registrados para calcular el promedio.")

    elif opt == 5:
        print("Gracias por usar el sistema. ¡Hasta pronto!")
        afirmacion = False

    else:
        print("Opción inválida. Intente nuevamente.")

        
        