class estudiante:

    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.__nota = nota

    def mostrar_nota(self):
        return self.__nota

    def cambiar_nota(self, nueva_nota):
        if nueva_nota >= 0 and nueva_nota <= 20:
            self.__nota = nueva_nota
        else:
            print("Error ")

mango = estudiante("mango", 12)

print(mango.mostrar_nota())

mango.cambiar_nota(19)

print(mango.mostrar_nota())
        