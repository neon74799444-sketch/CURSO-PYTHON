
dato = int(input("Ingresa un numero para la busqueda: "))

numeros = [1, 7, 5, 0, 4]
sensor=0

for x in range(len(numeros)):
    if numeros[x] == dato and sensor == 0:
        print("existe ")
        sensor =1
        break

if sensor == 0:
    print("no existe")


########################################




dato1 = int(input("Ingresa un numero para la busqueda: "))
numeros1 = [1, 7, 5, 0, 4]

if dato1 in numeros1:
    print("existe")
else:
    print("no existe")
    