gatos = ["peluche", "mango", "irbis", "thanos"]
for mascotas in gatos:
    print("Mascotas: ", mascotas)

gatos.append("botas")
gatos.append("oso")
print(gatos)
gatos.pop(5)
print("solo gatos: ", gatos)
gatos[4] = "grisly"
print("GATOS TOTALES: ", gatos)
print("CANTIDAD DE GATOS: ", len(gatos))

