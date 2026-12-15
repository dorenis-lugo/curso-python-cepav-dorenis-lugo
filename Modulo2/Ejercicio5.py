# Mayor de dos numeros
num1 = float(input("Introduce el primer número: "))
num2 = float(input("Introduce el segundo número: "))
if num1 > num2:
    print(f"El número {num1} es mayor que {num2}")
elif num2 > num1:
    print(f"El número {num2} es mayor que {num1}")
else:
    print(f"Los números {num1} y {num2} son iguales")