import utilidades


while True:

    print("\n===== MODULO DE UTILIDADES =====")
    print("Escribe 'salir' para terminar el programa.")

    # Solicitar fecha
    fecha = input("\nIngresa la fecha (dia-mes-año): ")

    if fecha.lower() == "salir":
        break

    try:
        print("\nUna semana despues:",
              utilidades.fecha_semana_despues(fecha))

        print("Un mes antes:",
              utilidades.fecha_mes_antes(fecha))

    except ValueError:
        print("Error: La fecha ingresada no es valida.")
        continue

    # Solicitar dos cadenas
    cad1 = input("\nIngresa la primera cadena: ")

    if cad1.lower() == "salir":
        break

    cad2 = input("Ingresa la segunda cadena: ")

    if cad2.lower() == "salir":
        break

    resultado = utilidades.comparar_cadenas(cad1, cad2)

    print("\nComparacion de cadenas:")
    print("Tienen la misma longitud:", resultado[0])
    print("Son iguales:", resultado[1])
    print("Son iguales ignorando mayusculas:", resultado[2])

    # Solicitar texto y palabra
    texto = input("\nIngresa un texto: ")

    if texto.lower() == "salir":
        break

    palabra = input("Ingresa la palabra que deseas contar: ")

    if palabra.lower() == "salir":
        break

    cantidad = utilidades.contar_palabra(texto, palabra)

    print("\nLa palabra aparece", cantidad, "veces.")

    # Solicitar nombre completo
    nombre = input("\nIngresa tu nombre completo: ")

    if nombre.lower() == "salir":
        break

    print("Nombre en mayusculas:",
          utilidades.nombre_mayusculas(nombre))

    print("\n===== FIN DE LA CONSULTA =====")


print("\nPrograma finalizado")
