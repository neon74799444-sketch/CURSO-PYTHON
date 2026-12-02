#podemos combinar raise con try y except
try:
    edad1 = int(input("Ingresa tu edad: "))

    if edad1 < 0:
        raise ValueError("La edad no puede ser negativa")

    print("Edad: ", edad1)

except ValueError as error:
    print("Error: ", error) 



#Como crear una excepcion
class EdadInvalidaError(Exception):
    pass


try:
    edad2 = int(input("Ingresa tu edad: "))

    if edad2 < 0:
        raise EdadInvalidaError("La edad no puede ser negativa")

    print("Edad: ", edad2)

except EdadInvalidaError as error:
    print("Edad invalida: ", error)

except ValueError:
    print("Debes ingresar un numero")


