nombres = ["Arturo", "Jose", "Eduardo", "Alonso", "Jean"]
nombres.sort()
print(nombres)
juegos = ["Forsaken", "Minecraft", "Plantas vs Zombies", "Clash of clans", "Geometry Dash"]
busqueda = input("Realizar busqueda: ")
print(busqueda)

if busqueda in juegos:
    print("Juego Encontrado")
else:
    print("Juego no encontrado")
############################
nombre = input("Escribe tu nombre: ")
print(nombre.strip())
nombre.upper()
print(nombre.upper())
############################
frutas = ["Manzana", "Pera", "Manzana", "Uva", "Manzana"]
elementos = frutas.count("Manzana")
print("Cantidad", elementos)
