ofertas = []
candidatos = []
perfiles = []

def mostrar_menu():
    print("""
____________________________________________________
|                                                  |
|         SISTEMA DE INFORMACIÓN - VIDA            |
|__________________________________________________|
|                                                  |
| 1. Registrar oferta laboral                      |
| 2. Registrar candidato                           |
| 3. Registrar perfil laboral                      |
| 4. Salir del sistema                             |
|__________________________________________________|
""")

def registrar_oferta():
    print("Registrar Oferta Laboral")
    titulo = input("Título del cargo: ").strip()
    empresa = input("Empresa: ").strip()
    oferta = {
        "titulo": titulo,
        "empresa": empresa
    }
    ofertas.append(oferta)
    print("Oferta registrada.")

def registrar_candidato():
    print("Registrar Candidato")
    nombre = input("Nombre del candidato: ").strip()
    tipo_vida = input("Tipo de vida del candidato: ").strip()
    candidato = {
        "nombre": nombre,
        "tipo_vida": tipo_vida
    }
    candidatos.append(candidato)
    print("Candidato registrado.")

def registrar_perfil():
    print("Registrar Perfil Laboral")
    nombre = input("Nombre del perfil: ").strip()
    habilidades = input("Habilidades (separadas por coma): ").strip().split(",")
    tipo_vida = input("Tipo de vida asociado: ").strip()
    perfil = {
        "nombre": nombre,
        "habilidades": [h.strip() for h in habilidades],
        "tipo_vida": tipo_vida
    }
    perfiles.append(perfil)
    print("Perfil laboral registrado.")

while True:
    mostrar_menu()
    opcion = input("Selecciona una opción (1-4): ").strip()

    if opcion == "1":
        registrar_oferta()
    elif opcion == "2":
        registrar_candidato()
    elif opcion == "3":
        registrar_perfil()
    elif opcion == "4":
        print("Gracias por usar el sistema. ¡Hasta pronto!")
        break
    else:
        print("Opción inválida. Intenta nuevamente.")
