

numeros = [7, 1, 3, 9, 2]

for i in range(len(numeros)):
    for j in range(len(numeros)-1):
        if numeros[j]> numeros[j+1]:
            temp = numeros[j]
            numeros[j]= numeros[j+1]
            numeros[j+1]= temp


print(numeros)


numeros2 = [7, 1, 3, 9, 2]

numeros2.sort()

print(numeros2)









