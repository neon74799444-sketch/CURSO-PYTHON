contraseña = ""
contador = 1

while contador <= 3:
    contraseña = input("Ingresar contraseña: ")

    if contraseña !="1234": 
        contador = contador + 1
        print("Acceso denegado ")
    else:
        print("Acceso permitido ") 
        contador = contador + 3
        