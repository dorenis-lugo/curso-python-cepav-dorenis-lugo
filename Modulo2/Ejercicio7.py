# Calculadora de descuentos 
precio = float(input("Introduce el precio del producto: "))
descuento = float(input("Introduce el porcentaje de descuento: "))
precio_descuento = precio - (precio * descuento / 100)
print(f"El precio con descuento es: {precio_descuento}")
