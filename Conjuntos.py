print("PRIMER EJERCICIO")
conjuntos = {"mango", "Irbiso", "mango", "peluche", "Irbiso", "Thanos"}
print(conjuntos)
print("SEGUNDO EJERCICIO")
Gatos = {"botas", "irbis", "thanos"}
Gatos.add("peluche")
Gatos.add("mango")
Gatos.add("mango") 
print(len(Gatos))
print(Gatos)
print("TERCER EJERCICIO")
a = {"mango", "botas", "Irbiso", "Thanos"}
b = {"mango", "peluche", "botas", "zoe"}
solucion1 = a.union(b)
solucion2 = a.intersection(b)
solucion3 = a.difference(b)
print(solucion1)
print(solucion2)
print(solucion3)
print("CUARTO EJERCICIO")
x = {"mango", "botas", "Irbiso", "Thanos", "peluche", "zoe"}
x.discard("botas")
x.remove("peluche")
print(x)
print("QUINTO EJERCICIO")
roblox = {"Neon", "Alex", "Daniel", "Joseph"}
minecraft = {"Neon", "Carlos", "Daniel", "Luis"}
union = roblox.union(minecraft)
interseccion = roblox.difference(minecraft)
print(union)
print(interseccion)
