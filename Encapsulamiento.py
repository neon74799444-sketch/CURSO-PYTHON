class gato :

    #constructor
    def __init__(self):
        self.__nombre="mango"
        self.__color="amarillo"

    #Getter y Setter (encapsulamiento)
    def getNombre(self):
        print(self.__nombre) 

    def getColor(self):
            print(self.__color)

    def setNombre(self, nombre):
         self.__nombre=nombre

    def setColor(self, color):
         self.__color=color


    #Metodos
    def mostrarInfo(self):
         print("Nombre: ", self.__nombre)
         print("Color: ", self.__color)







