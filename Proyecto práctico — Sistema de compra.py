def compras(nombre,precio,descuento=0):
    ldescuento = (precio * descuento) / 100

    preciof = precio - ldescuento
    return preciof

r1 = compras("yogurth",14)
r2 = compras("Chuleta",27,5)
r3 = compras("Laptop",4500,20)
print("primer resultado: ", r1)
print("segundo resultado: ", r2)
print("tercer resultado: ", r3)