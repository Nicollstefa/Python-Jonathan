# Gestión de Inventario Básico en una Empresa

afirmacion = True
opciones = []
mensaje = """
__________________________________
|                                |
|        MENU DE OPCIONES        |
|________________________________|
|                                |
|    1. Registrar Producto.      |
|    2. Mostrar Inventario.      |
|    3. Calcular Valor Total.    |
|    4. Buscar Producto.         |
|    5. Registar Venta.          | 
|    6. Salir del Sistema.       |
|________________________________|
"""
while afirmacion:
    print(mensaje)
    
    opt=int(input("Seleccione una opción: "))
    
    if opt == 1:
        print("""
        1. REGISTRAR PRODUCTO
        """)
        
        opciones.append({
            "nombre": input("Ingrese el nombre del producto: "),
            "precio unitario": float(input("Ingrese el precio del producto: ")),
            "cantidad": int(input("Ingrese la cantidad del producto: "))
        })
        print("Producto registrado exitosamente.")  
    elif opt == 2:
        print("""
        2. MOSTRAR INVENTARIO
        """)
        for producto in opciones:
            print(f"Nombre: {producto['nombre']}, Precio Unitario: {producto['precio unitario']}, Cantidad: {producto['cantidad']}")
    elif opt == 3:
        print("""
        3. CALCULAR VALOR TOTAL
        """)
        total = sum(item['precio unitario'] * item['cantidad'] for item in opciones)
        print(f"El valor total del inventario es: {total}")
    elif opt == 4:
        print("""
        4. BUSCAR PRODUCTO
        """)
        nombre_busqueda = input("Ingrese el nombre del producto a buscar: ")
        producto_encontrado = next((item for item in opciones if item['nombre'] == nombre_busqueda), None)
        if producto_encontrado:
            print(f"Producto encontrado: {producto_encontrado}")
        else:
            print("Producto no encontrado.")
    elif opt == 5:
        print("""
        5. REGISTRAR VENTA
        """)
        nombre_venta = input("Ingrese el nombre del producto a vender: ")
        producto_venta = next((item for item in opciones if item['nombre'] == nombre_venta), None)
        if producto_venta:
            cantidad_venta = int(input("Ingrese la cantidad a vender: "))
            if cantidad_venta <= producto_venta['cantidad']:
                producto_venta['cantidad'] -= cantidad_venta
                print(f"Venta registrada: {cantidad_venta} unidades de {nombre_venta}")
            else:
                print("Cantidad insuficiente en inventario.")
        else:
            print("Producto no encontrado.")
    elif opt == 6:
        print("""
        SALIR DEL SISTEMA
        """)
        afirmacion = False 
    else:
        print("Opción no valida, por favor seleccione una opción del 1 al 6")