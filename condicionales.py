c1 = float(input("primera calificacion: "))
c2 = float(input("segunda calificion: "))
c3 = float(input("tercera calificacion: "))
promedio = (c1 + c2 + c3) / 3
print("Promedio: ", promedio)
if promedio >= 18:
    print("A+")
elif promedio < 18 and promedio > 14:
    print("A")   
else: 
    print("B")
