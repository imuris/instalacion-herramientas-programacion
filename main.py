import matematicas
import validaciones


while True:

    print("\n===== PROGRAMA DE FUNCIONES =====")
    print("1. Funciones matematicas")
    print("2. Validaciones")
    print("3. Salir")

    opcion = input("\nSelecciona una opcion: ")

    if opcion == "1":

        print("\n--- FUNCIONES MATEMATICAS ---")

        try:
            radio = float(input("Ingresa el radio del circulo: "))

            if radio < 0:
                print("El radio no puede ser negativo.")
            else:
                print("Area del circulo:",
                      matematicas.area_circulo(radio))

                print("Perimetro del circulo:",
                      matematicas.perimetro_circulo(radio))

            numero = int(input("\nIngresa un numero para comprobar si es primo: "))
            print("¿Es primo?:", matematicas.es_primo(numero))

            numero = int(input("\nIngresa un numero para calcular su factorial: "))
            print("Factorial:", matematicas.factorial(numero))

        except ValueError as error:
            print("Error:", error)

    elif opcion == "2":

        print("\n--- VALIDACIONES ---")

        try:
            edad = int(input("Ingresa tu edad: "))
            print("¿Puede votar?:", validaciones.puede_votar(edad))

            texto = input("\nIngresa una palabra o frase: ")
            print("¿Es palindromo?:",
                  validaciones.es_palindromo(texto))

            email = input("\nIngresa un correo electronico: ")
            print("¿El correo es valido?:",
                  validaciones.es_email_valido(email))

        except ValueError:
            print("Error: Ingresa una edad numerica valida.")

    elif opcion == "3":
        print("\nPrograma finalizado")
        break

    else:
        print("\nOpcion no valida. Intenta nuevamente.")
