precio = float(input("Ingresa el precio original: "))

if precio < 0:
    print("El precio no puede ser negativo.")
elif precio <= 100:
    descuento = 0
elif precio <= 200:
    descuento = 0.10
elif precio <= 500:
    descuento = 0.20
else:
    descuento = 0.25

if precio >= 0:
    ahorro = precio * descuento
    precio_final = precio - ahorro
    print(f"Descuento aplicado: {descuento * 100:.0f}%")
    print(f"Importe descontado: ${ahorro:.2f}")
    print(f"Precio final: ${precio_final:.2f}")
