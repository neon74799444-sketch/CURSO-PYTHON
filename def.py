print("EJERCICIO UNO")
def saludar(nombre):
    print("Hola ", nombre, "Bienvenido al curso")

saludar("mango")

print("EJERCICIO DOS")
def sumar(a,b):
    resultado = a + b
    return resultado
numero = sumar(4,3)

print(numero)

print("EJERCICIO DOS EXTRA")
def sumando(a,b):
    return a + b 
numero = sumando(4,3)

print(numero)

print("EJERCICIO TRES")

x = int(input("Cual es tu edad?: "))

def verificar_edad(j):
    if x >= 18:
        print("Eres mayor de edad ")
    else:
        print("Eres menor de edad ")

verificar_edad(x)


    
