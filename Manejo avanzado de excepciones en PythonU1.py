try:
    x = int(input("Ingresa un número: "))
    resultado = 10 / x
    print("Resultado: ", resultado)

except:
    print("Error")



#ValueError
try:
    numero = int(input("Ingresa un numero: "))

except ValueError:
    print("Debes ingresar un numero valido")



#ZeroDivisionError
try:
    numero1 = int(input("Ingresa un numero: "))
    resultado1 = 100 / numero1
    print(resultado1)

except ZeroDivisionError:
    print("No puedes dividir entre cero")



#tambien se pueden usar varios except
try:
    numero2 = int(input("Ingresa un numero: "))
    resultado2 = 100 / numero2

    print("Resultado: ", resultado2)

except ValueError:
    print("Debes ingresar un numero")

except ZeroDivisionError:
    print("No puedes dividir entre cero")



##Capturar el mensaje del error con as

try:
    numero = int(input("Ingresa un numero: "))

except ValueError as error:
    print("Se produjo un error: ", error)



#Lanzar excepciones con raise
edad = -5

if edad < 0:
    raise ValueError("La edad no puede ser negativa")

#ejemplo:
precio = -50

if precio < 0:
    raise ValueError("El precio no puede ser negativo")



