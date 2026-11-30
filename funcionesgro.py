
# ingresa por teclado 3 numeros
# guardalos esos numeros en una lista
# crear una funcion que ordene esa lista y muestralos
# crear otra funcion que saque el promedio de los numeros que estan en la lista y lo muestras
# ingresa por teclado un numero
# creas una funcion de busqueda con el numero que ingresastes, lo buscas en la lista si esta o no esta

dato1 = float(input("primer número?: "))
dato2 = float(input("segundo número?: "))
dato3 = float(input("tercer número?: "))

lista = []
lista.append(dato1)
lista.append(dato2)
lista.append(dato3)


def ordenar(lista):

    for i in range(len(lista)):
        for j in range(len(lista)-1):
            if lista[j]> lista[j+1]:
                temp = lista[j]
                lista[j]= lista[j+1]
                lista[j+1]= temp
    print(lista)

ordenar(lista)



def promedio(lista):
    dcont = 0
    for r in range(len(lista)):
        dcont = dcont + lista[r]
    return dcont / len(lista)

prom = promedio(lista)
print(prom)

mango = int(input("Ingresa un número: "))



def busqueda(lista):
    dcCont = 0
    for d in range(len(lista)):
        if lista[d] == mango and dcCont == 0:
            print("existe ")
            dcCont = 1
            break

    if dcCont == 0:
        print("no existe")

busqueda(lista)
