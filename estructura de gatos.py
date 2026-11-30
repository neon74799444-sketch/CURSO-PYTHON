gatos = [
    {"nombre": "Mango", "nota1": 16, "nota2": 19, "nota3": 7},
    {"nombre": "Peluche", "nota1": 13, "nota2": 5, "nota3": 11},
    {"nombre": "Irbiso", "nota1": 18, "nota2": 15, "nota3": 12}
]


cantidad_de_comida = 0
for x in (gatos):
    cantidad_de_comida = cantidad_de_comida + x["nota1"] + x["nota2"] + x["nota3"]
    promedio = cantidad_de_comida / (len(x) - 1)
    print("PROMEDIO: ", x["nombre"] , ": " , promedio)

cantidad_de_comida1 = 0
cantidad_de_comida2 = 0
cantidad_de_comida3 = 0
cont=0
for g in gatos:
    cantidad_de_comida1 = cantidad_de_comida1 + gatos[cont]["nota1"] + gatos[cont]["nota2"] + gatos[cont]["nota3"]
    cont = cont + 1
    promedio1 = cantidad_de_comida1 / len(gatos)   
    print("PROMEDIO: ", g["nombre"] , ": " , promedio1)
    
