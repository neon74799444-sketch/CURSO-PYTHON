def mango(gatos, accion):
    print("GATO: ", gatos)
    print("ACCION: ", accion)

mango("peluche", "cuida")
mango("mango", "duerme")
mango("irbis", "juega")

########################
def operaciones(x,y):
    u = x + y
    t = x * y
    q = x / y
    c = x - y
    print("Resultado: ", u)
    print("Resultado: ", t)
    print("Resultado: ", q)
    print("Resultado: ", c)

operaciones(60,4)
###########################

dato1 = float(input("primer número: "))
dato2 = float(input("segundo número: "))
dato3 = float(input("tercer número: "))


def promedio (a,b,c):
    prom= a+b+c/3
    return prom    

resultado = promedio(dato1,dato2,dato3)
print("resultado: ", resultado)


