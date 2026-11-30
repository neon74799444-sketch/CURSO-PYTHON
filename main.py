import operaciones

print("=== CALCULADORA ===")

num1 = float(input("Ingresa el primer número: "))
num2 = float(input("Ingresa el segundo número: "))

print("Suma:", operaciones.sumar(num1, num2))
print("Resta:", operaciones.restar(num1, num2))
print("Multiplicación:", operaciones.multiplicar(num1, num2))
print("División:", operaciones.dividir(num1, num2))


