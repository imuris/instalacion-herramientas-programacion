
tema = input(
    "Escribe Shakira, Inception, Titanic, "
    "Stranger Things, Harry Potter o The Beatles: "
).strip().lower()

match tema:
    case "shakira":
        print("Shakira es una cantante colombiana.")
        print("Es conocida por canciones como Hips Don't Lie.")
        print("Su musica combina pop y ritmos latinos.")

    case "inception":
        print("Director: Christopher Nolan.")
        print("Ano: 2010.")
        print("Es una pelicula de ciencia ficcion sobre los suenos.")

    case "titanic":
        print("Director: James Cameron.")
        print("Ano: 1997.")
        print("Es una pelicula dramatica ambientada en el Titanic.")

    case "stranger things":
        print("Es una serie creada por los hermanos Duffer.")
        print("Combina ciencia ficcion, misterio y terror.")
        print("Se desarrolla en Hawkins, Indiana.")

    case "harry potter":
        print("Es una saga de libros escrita por J. K. Rowling.")
        print("Narra las aventuras de un joven mago.")
        print("La historia ocurre principalmente en Hogwarts.")

    case "the beatles":
        print("The Beatles fue una banda britanica.")
        print("Sus integrantes fueron John, Paul, George y Ringo.")
        print("Es una de las bandas mas influyentes de la historia.")

    case _:
        print("No hay informacion registrada sobre ese tema.")