# Calculadora simple sobre dos numeros y un operador: suma, resta, multiplicacion y division
num1 = float(input("Introduce el primer numero: "))
operador = input("Introduce el operador (+, -, *, /): ")
num2 = float(input("Introduce el segundo numero: "))


if operador == "+":
    resultado = num1 + num2
    print("El resultado es:", resultado)

elif operador == "-":
    resultado = num1 - num2
    print("El resultado es:", resultado)
elif operador == "*":
    resultado = num1 * num2
    print("El resultado es:", resultado)
elif operador == "/":
    if num2 == 0:
        print("Error: No se puede dividir entre cero.")
    else:
        resultado = num1 / num2
        print("El resultado es:", resultado)
else:
    print("Error: Operador no válido. Por favor, introduce +, -, * o /.")
    