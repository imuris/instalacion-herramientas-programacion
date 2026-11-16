peliculas = [
    {"titulo": "Titanic", "director": "James Cameron", "anio": 1997, "genero": "Drama", "duracion": 195},
    {"titulo": "Avatar", "director": "James Cameron", "anio": 2009, "genero": "Ciencia Ficcion", "duracion": 162},
    {"titulo": "Interestelar", "director": "Christopher Nolan", "anio": 2014, "genero": "Ciencia Ficcion", "duracion": 169},
    {"titulo": "Coco", "director": "Lee Unkrich", "anio": 2017, "genero": "Animacion", "duracion": 105},
    {"titulo": "El origen", "director": "Christopher Nolan", "anio": 2010, "genero": "Accion", "duracion": 148}
]

def filtrar_genero():
    genero = input("Ingresa el género que deseas buscar: ")

    for pelicula in peliculas:
        if pelicula["genero"].lower() == genero.lower():
            print(pelicula["titulo"], "-", pelicula["genero"])

def filtrar_anio():
    anio = int(input("Ingresa el año: "))

    for pelicula in peliculas:
        if pelicula["anio"] > anio:
            print(pelicula["titulo"], "-", pelicula["anio"])

def ordenar_ascendente():
    ordenadas = sorted(peliculas, key=lambda pelicula: pelicula["duracion"])

    for pelicula in ordenadas:
        print(pelicula["titulo"], "-", pelicula["duracion"], "minutos")

def ordenar_descendente():
    ordenadas = sorted(peliculas, key=lambda pelicula: pelicula["duracion"], reverse=True)

    for pelicula in ordenadas:
        print(pelicula["titulo"], "-", pelicula["duracion"], "minutos")

def calcular_promedio():
    suma = 0

    for pelicula in peliculas:
        suma += pelicula["duracion"]

    promedio = suma / len(peliculas)

    print("La duración promedio es:", promedio, "minutos")

while True:
    print("\n----- CATÁLOGO DE PELÍCULAS -----")
    print("1. Filtrar por género")
    print("2. Filtrar por año")
    print("3. Ordenar por duración ascendente")
    print("4. Ordenar por duración descendente")
    print("5. Calcular duración promedio")
    print("6. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        filtrar_genero()
    elif opcion == "2":
        filtrar_anio()
    elif opcion == "3":
        ordenar_ascendente()
    elif opcion == "4":
        ordenar_descendente()
    elif opcion == "5":
        calcular_promedio()
    elif opcion == "6":
        print("Saliendo del catálogo...")
        break
    else:
        print("Opción no válida.")