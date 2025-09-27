def obtener_mascotas():
    mascotas = [
        {'nombre': 'Luna',  'especie': 'perro',  'edad': 2, 'energia': 'alta',  'compat_con_ninos': 'si'},
        {'nombre': 'Milo',  'especie': 'gato',   'edad': 1, 'energia': 'media', 'compat_con_ninos': 'si'},
        {'nombre': 'Bunny', 'especie': 'conejo', 'edad': 3, 'energia': 'baja',  'compat_con_ninos': 'no'},
        {'nombre': 'Rex',   'especie': 'perro',  'edad': 6, 'energia': 'media', 'compat_con_ninos': 'si'},
        {'nombre': 'Nube',  'especie': 'gato',   'edad': 4, 'energia': 'baja',  'compat_con_ninos': 'si'},
        {'nombre': 'Zeus',  'especie': 'perro',  'edad': 0, 'energia': 'alta',  'compat_con_ninos': 'no'}
    ]
    return mascotas

def mostrar_detalles(mostrar):
    print("   ")
    print("Nombre:", mostrar["nombre"])
    print("Especie:", mostrar["especie"])
    print("Edad", mostrar["edad"], "años")
    print("Energía:", mostrar["energia"])
    print("Compatible con niños:", mostrar["compat_con_ninos"])
    print("   ")

def filtrar_mascotas(preferencias, lista_mascotas):
    similitudes = []
    for mostar in lista_mascotas:
        matches = 0

        if preferencias["especie"] == "cualquiera" or mostar["especie"].lower() == preferencias["especie"]:
            matches += 1
        
        if mostar["edad"] >= preferencias["edad_min"] and mostar["edad"] <= preferencias["edad_max"]:
            matches += 1 
        
        if preferencias["energia"] == "cualquiera" or mostar["energia"].lower() == preferencias["energia"]:
            matches += 1
        
        if preferencias["tiene_ninos"] == "no":
            matches += 1
        else: 
            if mostar["compat_con_ninos"].lower() == "si":
                matches += 1
        
        if matches >= 3:
            similitudes.append(mostar)
    
    return similitudes

def main():
    mascotas = obtener_mascotas()

    especie = input("¿Qué especie deseas adoptar? (perro/gato/conejo) o escribe 'cualquiera': ").strip().lower()

    try:
        edad_min = int(input("Edad mínima (años): ").strip())
    except:
        edad_min = 0  # si el usuario no escribe número, asumimos 0

    try:
        edad_max = int(input("Edad máxima (años): ").strip())
    except:
        edad_max = 100
    
    energia = input("Nivel de energía deseado (alta/media/baja) o 'cualquiera': ").strip().lower()
    tiene_ninos = input("¿Tienes niños en casa? (si/no): ").strip().lower()

    preferencias = {
        'especie': especie,
        'edad_min': edad_min,
        'edad_max': edad_max,
        'energia': energia,
        'tiene_ninos': tiene_ninos
    }
    
    compatibles = filtrar_mascotas(preferencias, mascotas)

    if len(compatibles) == 0:
        print("Lo siento, no encontramos mascotas que coincidan con tus preferencias.")
        return

    concuerda = 0
    while concuerda < len(compatibles):
        pet = compatibles[concuerda]
        print("\nOpción", concuerda + 1, "de", len(compatibles))
        mostrar_detalles(pet)

        decision = input("¿Quieres adoptar a esta mascota? (si/no) o escribe 'salir' para terminar: ").strip().lower()
        if decision == 'si':
            print("¡Felicidades! Has adoptado a", pet['nombre'])
            return
        elif decision == 'salir':
            print("Has terminado la búsqueda. ¡Gracias por usar AdoptaUnaMascota!")
            return
        else:
            concuerda += 1

    print("Has visto todas las opciones. Si cambias de opinión, vuelve pronto. ¡Gracias!")

if __name__ == "__main__":
    main()
