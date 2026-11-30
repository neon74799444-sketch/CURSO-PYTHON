try:
    num1 = float(input("Ingresa el primer número: "))
    num2 = float(input("Ingresa el segundo número: "))

    operacion = input("Ingresa la operación (+, -, *, /): ")

    if operacion == "+":
        resultado = num1 + num2

    elif operacion == "-":
        resultado = num1 - num2

    elif operacion == "*":
        resultado = num1 * num2

    elif operacion == "/":
        resultado = num1 / num2

    else:
        resultado = None
        print("Operación inválida.")

    if resultado is not None:
        print("Resultado:", resultado)

except ValueError:
    print("Error: debes ingresar números.")

except ZeroDivisionError:
    print("Error: no puedes dividir entre cero.")

finally:
    print("Calculadora finalizada.")