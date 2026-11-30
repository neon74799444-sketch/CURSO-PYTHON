class Animal:

    def hacer_sonido(self):
        print("El animal hace un sonido")


class Perro(Animal):

    def hacer_sonido(self):
        print("Guau")


class Gato(Animal):

    def hacer_sonido(self):
        print("Miau")


perro1 = Perro()
gato1 = Gato()

perro1.hacer_sonido()
gato1.hacer_sonido()