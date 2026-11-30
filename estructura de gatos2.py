gatos = []

cantidad_de_gatos = int(input("Cuantos gatos hay?: "))

for g in range(cantidad_de_gatos):
    print("\nRegistro", g + 1)
    nombre = input("Nombre del gato: ")
    puntos = int(input("Cantidad de puntos: "))

    gato = {
        "nombre": nombre,
        "puntos": puntos
    }
    gatos.append(gato)

print("\n===== REGISTRO DE GATOS =====")

cont = 0 
for gato in gatos:
    print("\nRegristro: ", gato["nombre"])
    print("Puntos: ", gato["puntos"])

    cont = cont + gato["puntos"]
    if gato["puntos"] >= 11:
        print("Gato aprobado")
    else:
        print("Gato desaprobado")
promedio = cont / len(gatos)
print("\n===== RESULTADOS FINALES =====")
print("Cantidad de Gatos:", len(gatos))
print("Promedio general:", promedio)
