while True:

    print("\n=== REGISTRO DE JUGADORES ===")
    print("1. Registrar jugador")
    print("2. Ver jugadores")
    print("3. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":

        nombre = input("Nombre: ")

        try:
            nivel = int(input("Nivel: "))
            monedas = int(input("Monedas: "))

            with open("jugadores.txt", "a", encoding="utf-8") as archivo:
                archivo.write(f"Nombre: {nombre}\n")
                archivo.write(f"Nivel: {nivel}\n")
                archivo.write(f"Monedas: {monedas}\n")
                archivo.write("--------------------\n")

            print("Jugador registrado.")

        except ValueError:
            print("Error: nivel y monedas deben ser números.")

    elif opcion == "2":

        try:
            with open("jugadores.txt", "r", encoding="utf-8") as archivo:
                contenido = archivo.read()

            print("\n=== JUGADORES ===")
            print(contenido)

        except FileNotFoundError:
            print("Todavía no existen jugadores registrados.")

    elif opcion == "3":
        print("Programa finalizado.")
        break

    else:
        print("Opción inválida.")