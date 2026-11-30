class Jugador:

    juego = "MysteryGame"

    def __init__(self, nombre):
        self.nombre = nombre
        print(self.nombre)


jugador1 = Jugador("Neon")
jugador2 = Jugador("Shadow")

jugador2.juego="mango game"

print(jugador1.juego)
print(jugador2.juego)
######################



