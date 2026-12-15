import random
numero_secreto = random.randint(1, 100) 
intento = 0
print ("Bienvenido al juego de adivinanza de numeros")

while True:
    entrada = input("introduce tu numero:")

    try:
        intento = int(entrada)
    except ValueError:
            print("Por favor ingresa un numero valido. Intenta de nuevo ")
            continue
    intentos += 1
    if intento < numero_secreto:
        print("El numero secreto es mayor que") 
    elif intento > numero_secreto:
        print("El numero secreto es menor que")
    else:
        print(f"¡Felicidades! Has adivinado el numero secreto.")
        break

