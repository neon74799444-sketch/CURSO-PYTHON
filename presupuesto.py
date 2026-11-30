a = float(input("Cuanto dinero tienes?: "))
c = float(input("Cuanto esta el cuaderno?: "))
l = float(input("Cuanto esta el lapicero?: "))
m = float(input("Cuanto esta la mochila: "))

gasto_total = c + l + m
cuanto_dinero_resta = a - gasto_total
print("Gasto Total: ", gasto_total)
print("Dinero restante: ", cuanto_dinero_resta)

