estudiantes = []

cantidad = int(input("¿Cuántos estudiantes registrarás?: "))

for i in range(cantidad):

    print("\nRegistro número", i + 1)

    nombre = input("Nombre del estudiante: ")
    nota = float(input("Nota del estudiante: "))

    estudiante = {
        "nombre": nombre,
        "nota": nota
    }

    estudiantes.append(estudiante)
print("\n===== REGISTRO DE ESTUDIANTES =====")

suma = 0

for estudiante in estudiantes:

    print("\nNombre:", estudiante["nombre"])
    print("Nota:", estudiante["nota"])

    suma = suma + estudiante["nota"]

    if estudiante["nota"] >= 11:
        print("Estado: Aprobado")
    else:
        print("Estado: Desaprobado")


promedio = suma / len(estudiantes)

print("\n===== RESULTADOS FINALES =====")
print("Cantidad de estudiantes:", len(estudiantes))
print("Promedio general:", promedio)


#print(estudiantes)


for x in estudiantes:
    for y in range(len(estudiantes) + 1):
       max(x["nota"])


