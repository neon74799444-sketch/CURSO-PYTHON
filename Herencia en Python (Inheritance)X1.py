class Personaje:

    def __init__(self, nombre, vida):
        self.nombre = nombre
        self.vida = vida

    def mostrar_info(self):
        print("Nombre:", self.nombre)
        print("Vida:", self.vida)


class Hechicero(Personaje):

    def __init__(self, nombre, vida, arma):
        super().__init__(nombre, vida)
        self.arma = arma

    def mostrar_arma(self):
        print("Arma:", self.arma)

class Mago(Personaje):

    def __init__(self, nombre, vida, mana):
        super().__init__(nombre, vida)
        self.mana = mana

    def mostrar_mana(self):
        print("Mana:", self.mana)

hechicero1 = Hechicero("Neon", 170, "divine flame")
mago1 = Mago("Mango", 80, 150)

hechicero1.mostrar_info()
hechicero1.mostrar_arma()

print("----------------")

mago1.mostrar_info()
mago1.mostrar_mana()