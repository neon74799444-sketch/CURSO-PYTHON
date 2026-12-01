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
        print("Mana:", self.energia)

    def habilidad(self):
        print("Destello Nocturno")
        