TASA_USD = 0.058
TASA_EUR = 0.050
TASA_THB = 1.95
TASA_JPY = 8.75
TASA_KRW = 80.0
TASA_AUD = 0.089
TASA_PEN = 0.22
TASA_CAD = 0.080
TASA_VES = 15.0
TASA_ARS = 85.0

pesos = float(input("Ingresa la cantidad en pesos mexicanos: "))

if pesos < 0:
    print("La cantidad no puede ser negativa.")
else:
    print("\nSelecciona la moneda:")
    print("1. Dolar estadounidense (USD)")
    print("2. Euro (EUR)")
    print("3. Baht tailandes (THB)")
    print("4. Yen japones (JPY)")
    print("5. Won surcoreano (KRW)")
    print("6. Dolar australiano (AUD)")
    print("7. Sol peruano (PEN)")
    print("8. Dolar canadiense (CAD)")
    print("9. Bolivar venezolano (VES)")
    print("10. Peso argentino (ARS)")

    opcion = input("Elige una opcion (1-10): ")

    match opcion:
        case "1":
            resultado = pesos * TASA_USD
            moneda = "USD"
        case "2":
            resultado = pesos * TASA_EUR
            moneda = "EUR"
        case "3":
            resultado = pesos * TASA_THB
            moneda = "THB"
        case "4":
            resultado = pesos * TASA_JPY
            moneda = "JPY"
        case "5":
            resultado = pesos * TASA_KRW
            moneda = "KRW"
        case "6":
            resultado = pesos * TASA_AUD
            moneda = "AUD"
        case "7":
            resultado = pesos * TASA_PEN
            moneda = "PEN"
        case "8":
            resultado = pesos * TASA_CAD
            moneda = "CAD"
        case "9":
            resultado = pesos * TASA_VES
            moneda = "VES"
        case "10":
            resultado = pesos * TASA_ARS
            moneda = "ARS"
        case _:
            resultado = None
            moneda = ""

    if resultado is not None:
        print(f"Resultado: {resultado:.2f} {moneda}")
    else:
        print("Opcion no valida.")
