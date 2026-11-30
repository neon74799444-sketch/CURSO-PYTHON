class Jugador:

    def __init__(self, nombre, vida):
        self.nombre = nombre
        self.__vida = vida

    def mostrar_vida(self):
        print("Vida:", self.__vida)

    def cambiar_vida(self, nueva_vida):
        if nueva_vida >= 0 and nueva_vida <= 100:
            self.__vida = nueva_vida
        else:
            print("Vida inválida")


jugador1 = Jugador("Neon", 100)

jugador1.mostrar_vida()

jugador1.cambiar_vida(50)
jugador1.mostrar_vida()

jugador1.cambiar_vida(150)
#################################################

class Producto:

    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.__precio = precio

    def obtener_precio(self):
        return self.__precio

    def cambiar_precio(self, nuevo_precio):
        if nuevo_precio >= 0:
            self.__precio = nuevo_precio
        else:
            print("Precio inválido")


producto1 = Producto("Teclado", 80)

print(producto1.obtener_precio())

producto1.cambiar_precio(100)

print(producto1.obtener_precio())