#Registro
class ErrordeRegistro(Exception):
    pass


def registrar_usuario():

    try:
        nombre = input("Ingresa tu nombre: ")

        edad = int(input("Ingresa tu edad: "))

        if edad < 0:
            raise ErrordeRegistro("La edad no puede ser negativa")

        print("\nRegistro exitoso")
        print("Nombre: ", nombre)
        print("Edad: ", edad)

    except ValueError:
        print("Error: debes ingresar una edad numerica")

    except ErrordeRegistro as error:
        print("Error: ", error)

    else:
        print("Datos procesados correctamente")

    finally:
        print("Proceso finalizado")


registrar_usuario()