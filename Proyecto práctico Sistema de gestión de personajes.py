class Personaje:

    def __init__(self, nombre, vida):
        self.nombre = nombre
        self.__vida = vida

    def mostrar_info(self):
        print("Nombre:", self.nombre)

    def mostrar_vida(self):
        print("Vida:", self.__vida)

    def habilidad(self):
        print("El personaje utiliza una habilidad")

class Guerrero(Personaje):

    def __init__(self, nombre, vida, arma):
        super().__init__(nombre, vida)
        self.arma = arma

    def mostrar_arma(self):
        print("Arma: ", self.arma)

    def habilidad(self):
        print("El guerrero utiliza su habilidad de combate")

class Hechicero(Personaje):

    def __init__(self, nombre, vida, katana):
        super().__init__(nombre, vida)
        self.katana = katana

    def mostrar_arma(self):
        print("Arma: ", self.katana)

    def habilidad(self):
        print("Corte Normal Enfocado")

class Mago(Personaje):

    def __init__(self, nombre, vida, energia):
        super().__init__(nombre, vida)
        self.energia = energia

    def mostrar_mana(self):
        print("Energia: ", self.energia)

    def habilidad(self):
        print("Destello Nocturno")


def ejecutar_habilidad(personaje):
    personaje.habilidad()

Guerrero1 = Guerrero("Mangocio", 100, "la mangada")
Hechicero1 = Hechicero("Irbiso", 120, "EnerIbisada")
Mago1 = Mago("Peluche", 80, 700)

print("=== GUERRERO ===")
Guerrero1.mostrar_info()
Guerrero1.mostrar_vida()
Guerrero1.mostrar_arma()

print("\n=== MAGO ===")
Mago1.mostrar_info()
Mago1.mostrar_vida()
Mago1.mostrar_mana()

print("\n=== HECHICERO ===")
Hechicero1.mostrar_info()
Hechicero1.mostrar_vida()
Hechicero1.mostrar_arma()

print("\n=== HABILIDADES ===")

personajes = [Guerrero1, Mago1, Hechicero1]

for personaje in personajes:
    ejecutar_habilidad(personaje)