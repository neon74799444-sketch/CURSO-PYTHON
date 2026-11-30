import json

def guardar_jugador():
    nombre = input("Nombre del jugador: ")

    try:
        nivel = int(input("Nivel: "))
        monedas = int(input("Monedas: "))

        jugador = {
            "nombre": nombre,
            "nivel": nivel,
            "monedas": monedas
        }

        with open("perfiles.json", "w", encoding="utf-8") as archivo:
            json.dump(jugador, archivo, indent=4)

        print("Perfil guardado.")

    except ValueError:
        print("Error: nivel y monedas deben ser números.")

def mostrar_jugador():
    try:
        with open("perfiles.json", "r", encoding="utf-8") as archivo:
            jugador = json.load(archivo)

        print("\n=== PERFIL ===")
        print("Nombre:", jugador["nombre"])
        print("Nivel:", jugador["nivel"])
        print("Monedas:", jugador["monedas"])

    except FileNotFoundError:
        print("No existe un perfil guardado.")

while True:
    print("\n=== SISTEMA DE PERFILES ===")
    print("1. Guardar perfil")
    print("2. Mostrar perfil")
    print("3. Salir")

    opcion = input("Selecciona: ")

    if opcion == "1":
        guardar_jugador()

    elif opcion == "2":
        mostrar_jugador()

    elif opcion == "3":
        print("Programa finalizado.")
        break

    else:
        print("Opción inválida.")