mango_juegos = ["Pelotita", "Dormir", "Comida", "Mimos", "Mueble"]
mango_juegos.sort()

print("Lista de mango juegos: ", mango_juegos)
busqueda = input("Que mango juego buscas?: ")
busqueda = busqueda.lower()


encontrado = False
for mango in mango_juegos:
    if mango.lower() == busqueda:
        encontrado = True
        break

if encontrado:
    print("Mango juego encontrado")
else:
    print("Mango juego no encontrado")
