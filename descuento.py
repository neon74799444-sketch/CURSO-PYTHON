precio = float(input("Cuanto cuesta el producto? "))
descuento = float(input("Que porcentaje de descuento tiene? "))
dinero_descontado = precio * descuento / 100
precio_final = precio - dinero_descontado
print("Descuento aplicado: ", dinero_descontado)
print("Precio final: ", precio_final)
