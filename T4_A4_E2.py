contactos = []

def agregar_contacto():
    nombre = input("Ingresa el nombre: ")
    telefono = input("Ingresa el teléfono: ")
    email = input("Ingresa el correo electrónico: ")

    contacto = {
        "nombre": nombre,
        "telefono": telefono,
        "email": email
    }

    contactos.append(contacto)
    print("Contacto agregado correctamente.")

def buscar_contacto():
    nombre = input("Ingresa el nombre que deseas buscar: ")

    for contacto in contactos:
        if contacto["nombre"].lower() == nombre.lower():
            print("Nombre:", contacto["nombre"])
            print("Teléfono:", contacto["telefono"])
            print("Email:", contacto["email"])
            return

    print("Contacto no encontrado.")

def eliminar_contacto():
    nombre = input("Ingresa el nombre del contacto que deseas eliminar: ")

    for contacto in contactos:
        if contacto["nombre"].lower() == nombre.lower():
            contactos.remove(contacto)
            print("Contacto eliminado correctamente.")
            return

    print("Contacto no encontrado.")

def listar_contactos():
    if len(contactos) == 0:
        print("La agenda está vacía.")
    else:
        for contacto in contactos:
            print("--------------------")
            print("Nombre:", contacto["nombre"])
            print("Teléfono:", contacto["telefono"])
            print("Email:", contacto["email"])

while True:
    print("\n----- AGENDA DE CONTACTOS -----")
    print("1. Agregar contacto")
    print("2. Buscar contacto")
    print("3. Eliminar contacto")
    print("4. Listar contactos")
    print("5. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        agregar_contacto()
    elif opcion == "2":
        buscar_contacto()
    elif opcion == "3":
        eliminar_contacto()
    elif opcion == "4":
        listar_contactos()
    elif opcion == "5":
        print("Saliendo de la agenda...")
        break
    else:
        print("Opción no válida.")