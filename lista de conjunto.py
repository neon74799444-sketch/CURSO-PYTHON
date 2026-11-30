#se tiene dos listas con numeros aletorios de 5 elementos
  #se requiere que crees una nueva lista y agregues los numeros los numeros iguales de las dos listas.
# y mostrar la nueva lista
contador=0
irbis = []
mango = [7, 3, 9, 5, 1]
peluche = [4, 6, 7, 3, 1]
for m in range(len(mango)):
    for m1 in range(len(peluche)):
        if mango[m] == peluche[m1]:
             irbis.append(mango[m]) 
             contador=contador+1
print(irbis)
####################################### 77777
