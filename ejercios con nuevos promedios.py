estudiantes = [
    {"nombre": "grover", "nota": 19},  
    {"nombre": "jean", "nota": 17},  
    {"nombre": "julian", "nota": 11}
]
cont = 0
for estudiante in estudiantes:
    cont = cont + estudiante["nota"]

promedio = cont / len(estudiantes)
print("Promedio: ", promedio)

        