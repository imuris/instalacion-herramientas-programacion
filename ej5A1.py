mes = int(input("Ingresa el numero del mes (1-12): "))

match mes:
    case 3 | 4 | 5:
        print("Primavera")
    case 6 | 7 | 8:
        print("Verano")
    case 9 | 10 | 11:
        print("Otono")
    case 12 | 1 | 2:
        print("Invierno")
    case _:
        print("Mes no valido.")
