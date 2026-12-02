class NotaInvalidaError(Exception):
    pass

try: 
    nota = int(input("Cual es tu nota??? "))


    if nota < 0 and nota > 20:
        raise NotaInvalidaError("Es un error ")
    
    print("Nota: ", nota)

except NotaInvalidaError as error:
    print("Nota invalida: ", error)

except ValueError:
    print("Debes ingresar un numero ")

    
    
