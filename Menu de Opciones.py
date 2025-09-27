# Declaraccion de variables 

afirmacion = True
mensaje = """
_____________________________________________________
|                                                   |
|                 MENU DE OPCIONES                  |
|___________________________________________________|
|                                                   |
|      1. Programa de Suma                          |
|      2. Programa de Nota                          |
|      3. Programa de Retiro cajero automatico      |
|      4. Gestor de Tareas                          |
|      5. Salir                                     |
|___________________________________________________|
"""
while afirmacion:
    print(mensaje)
    
    opt=int(input("Seleccione una opción: "))
    
    if opt == 1:
        print("""
Programa de Suma
              """)
        
        def sumar_dos_numeros(a, b):
            return a + b
        numero1 = int(input("- Ingrese el primer número: "))
        numero2 = int(input("- Ingrese el segundo número: "))
        resultado = sumar_dos_numeros(numero1, numero2)
        print("""
La suma es: """, resultado)
        
    elif opt == 2:
        print("""
Programa de Nota
              """)
        materia1 = input("Ingrese la materia: ")
        nota1 = int(input("Ingrese la primera nota: "))
        print("   ")
        materia2 = input("Ingrese la materia: ")
        nota2 = int(input("Ingrese la segunda nota: "))
        print("   ")
        materia3 = input("Ingrese la materia: ")
        nota3 = int(input("Ingrese la tercera nota: "))
        print("   ")
        materia4 = input("Ingrese la materia: ")
        nota4 = int(input("Ingrese la cuarta nota: "))
        print("   ")
        materia5 = input("Ingrese la materia: ")
        nota5 = int(input("Ingrese la quinta nota: "))
        print("   ")
        promedio = (nota1 + nota2 + nota3 + nota4 + nota5) / 5
        print("   ")
        print("Promedio: " + str(promedio))
        print("   ")
        if promedio > 90:
            print("Promedio sobresaliente.")

        elif promedio >= 60:
            print("Pasaste, pero puedes mejorar.")

        else:
            print("No pasaste.")

    elif opt == 3:
        print("""
Programa de Retiro cajero automatico""")
        
        tarjeta_correcta = "1234-5678-9012-3456"
        tarejta_ingresada = ""

        while tarejta_ingresada != tarjeta_correcta:
            tarejta_ingresada = input("""
Ingrese el numero de su tarjeta: """)
            if tarejta_ingresada != tarjeta_correcta:
                print("Numero incorrecto, intente de nuevo")
        
        def consultar_saldo():
            return int(input("""
Ingrese la cantidad a consultar: """))
        if consultar_saldo() >= 10000:
            print("""
Saldo suficiente para retirar.""")
        else:
            print("""
Saldo insuficiente.""")
        saldo_a_retirar = 95000

        def retirar_dinero(saldo_a_retirar):
            cantidad = int(input("""Ingrese la cantidad a retirar: """))

            if cantidad < saldo_a_retirar:
                print("""
Saldo insuficiente. Transacción cancelada.""")
            
            else: 
                saldo_a_retirar -= cantidad 
                print(f"""
Retiro exitoso. Ha retirado {cantidad}.""")
                print(f"""
Su saldo actual es: {saldo_a_retirar}""")
                return saldo_a_retirar
        print("   ")    
        saldo = retirar_dinero(saldo_a_retirar)
        print(""" 
Vuelva pronto!""")
    
    elif opt == 4:
        print("""
Gestor de Tareas """)

        estados_posibles = {"Pendiente", "Completada"}

        tareas = []
        print("   ")
        n = int(input("¿Cuántas tareas quieres registrar? "))
        print("   ")
        for i in range(n):
            print(f"- Tarea {i+1} -")
            nombre = input("Nombre de la tarea: ")
            inicio = input("Hora de inicio: ")
            fin = input("Hora de fin: ")
            detalle = input("Detalle de la tarea: ")

            estado = input("Estado (Pendiente/Completada): ")
            if estado not in estados_posibles:
                print("Estado no válido, se pondrá como 'Pendiente'")
                estado = "Pendiente"

            horas = (inicio, fin)

            tarea = {
                "horas": horas,
                "detalle": detalle,
                "estado": estado
            }

            tareas.append(tarea)

        print("- LISTA DE TAREAS -")
        for i, tarea in enumerate(tareas, start=1):
            print(f"\nTarea {i}: {tarea.get('nombre')}")
            print(f"   Hora de inicio: {tarea['horas'][0]}")
            print(f"   Hora de fin: {tarea['horas'][1]}")
            print(f"   Detalle: {tarea['detalle']}")
            print(f"   Estado: {tarea['estado']}")



    elif opt == 5:
        print("Salir")
        afirmacion = False
    
    else:
        print("Opción no válida. Por favor, seleccione una opción del 1 al 5.")
        