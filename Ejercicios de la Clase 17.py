def presentacion(nombre,edad,pais):
    print("Nombre: ", nombre)
    print("Edad: ", edad)
    print("País: ", pais)

presentacion("Mango",2,"Perú")

def multiplicar(a,b,c):
    return a * b * c

r = multiplicar(8,3,7)
print(r)

def crear_jugador(Nombre,Vida=100,Nivel=1):
    print("Nombre: ", Nombre)
    print("Vida: ", Vida)
    print("Nivel: ", Nivel)

crear_jugador("noob")
crear_jugador("guest",110,7)
crear_jugador("eliot",80)

def informacion(Nombre,Edad,Juego_favorito):
    print("Nombre: ", Nombre)
    print("Edad: ", Edad)
    print("Juego favorito: ", Juego_favorito)

informacion(Nombre="Mango", Edad=2,Juego_favorito="Minecraft")

def compras(nombre,precio,descuento=0):
    descuento1 = (precio * descuento) / 100

    preciof = precio - descuento1
    return preciof

r1 = compras("leche de Caja",14)
r2 = compras("Pollo entero",25)
r3 = compras("Bolsa de comida de gato",168,15)
print("primer resultado: ", r1)
print("segundo resultado: ", r2)
print("tercer resultado: ", r3)
