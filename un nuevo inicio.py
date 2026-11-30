gatos = [
    {"nombre": "mangocio", "nota": 18},
    {"nombre": "irbiso", "nota": 16},
    {"nombre": "peluchiso", "nota": 14},
    {"nombre": "zoe", "nota": 10}
]

for gatos in gatos:
    print("GATOS: ", gatos["nombre"])
    if gatos["nota"] >= 11:
        print("Gato aprobado ")
    else:
        print("Gato desaprobado")
