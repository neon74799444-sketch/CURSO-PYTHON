import ejercicioZ2

print("DIVISION :) ")
try:
    n1 = float(input("Primer número: "))
    n2 = float(input("Segundo número: "))

    print("Dividir: ", ejercicioZ2.dividir(n1,n2))
except ZeroDivisionError:
    print("Error: no puedes dividir entre cero.")



