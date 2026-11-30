# GALAGA BASICO

ancho = 15

nave = 7
enemigo = 3

vidas = 3
puntos = 0

while vidas > 0:

    print("\n" * 2)

    print("====================")
    print("      GALAGA")
    print("====================")

    print("Puntos:", puntos)
    print("Vidas:", vidas)

    # Dibujar pantalla

    for columna in range(ancho):

        if columna == nave:
            print("A", end=" ")

        elif columna == enemigo:
            print("E", end=" ")

        else:
            print(".", end=" ")

    print()

    print("--------------------")
    print("A = Izquierda")
    print("D = Derecha")
    print("F = Disparar")
    print("X = Salir")

    tecla = input("Movimiento: ").lower()

    # Movimiento de la nave

    if tecla == "a" and nave > 0:
        nave = nave - 1

    elif tecla == "d" and nave < ancho - 1:
        nave = nave + 1

    # Disparar

    elif tecla == "f":

        if nave == enemigo:
            print("¡ENEMIGO DESTRUIDO!")
            puntos = puntos + 1
            enemigo = (enemigo + 4) % ancho

        else:
            print("¡FALLASTE!")
            vidas = vidas - 1

    elif tecla == "x":
        break

    else:
        print("Movimiento incorrecto")

print("\nFIN DEL JUEGO")
print("Puntuacion final:", puntos)
