def calcular_promedio(p1,p2,p3):
    igual = (p1 + p2 + p3) / 3
    return igual

promedio = calcular_promedio(18,19,14) / 3
print(promedio)

def presentarse(nombre,edad):
    print("Nombre: ", nombre)
    print("Edad: ", edad)

presentarse(
    nombre="Peluche", edad=2
    )

def juego(personaje,vida=100):
    print("Personaje: ", personaje)
    print("Vida: ", vida)

juego("noob")
juego("eliot", 80)

def crear(Nombre,Vida = 100,Nivel = 1):
    print("Nombre: ", Nombre)
    print("Vida: ", Vida)
    print("Nivel: ", Nivel)

crear("Mango",170)
crear("Peluche",200, 7)
crear("Irbis")