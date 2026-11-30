class Perro:

    def hacer_sonido(self):
        print("Guau")


class Perro:

    def hacer_sonido(self):
        print("Guau")


class Gato:

    def hacer_sonido(self):
        print("Miau")


class Pajaro:

    def hacer_sonido(self):
        print("Pío")


def escuchar_animal(animal):
    animal.hacer_sonido()


perro1 = Perro()
gato1 = Gato()
pajaro1 = Pajaro()

escuchar_animal(perro1)
escuchar_animal(gato1)
escuchar_animal(pajaro1)