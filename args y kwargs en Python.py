def sumar(*numeros):

    for numero in numeros:
        print(numero)

l1 = [5, 10, 15, 20]
l2 = [8, 16, 24, 32]

resultado = sumar(l1,l2)

# Ejercicio 1
def sumar_numeros(*numero):
    dlcont = 0

    for numeros in numero:
        dlcont = dlcont + numeros
    return dlcont

r = sumar_numeros(5, 18, 26, 2)
print(r)

#########################
print()

