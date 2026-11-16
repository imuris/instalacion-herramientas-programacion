estudiante = {}

estudiante["nombre"] = input("Ingresa el nombre del estudiante: ")
estudiante["edad"] = int(input("Ingresa la edad: "))
estudiante["carrera"] = input("Ingresa la carrera: ")
estudiante["promedio"] = float(input("Ingresa el promedio: "))

print("\n----- FICHA DEL ESTUDIANTE -----")
print("Nombre:", estudiante["nombre"])
print("Edad:", estudiante["edad"])
print("Carrera:", estudiante["carrera"])
print("Promedio:", estudiante["promedio"])