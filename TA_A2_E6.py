matriz = []
transpuesta = []

print("Ingresa los valores de la matriz:")

for i in range(3):
    fila = []
    for j in range(3):
        num = int(input("Ingresa un número: "))
        fila.append(num)
    matriz.append(fila)

for i in range(3):
    fila = []
    for j in range(3):
        fila.append(matriz[j][i])
    transpuesta.append(fila)

print("Matriz original:")

for fila in matriz:
    print(fila)

print("Matriz transpuesta:")

for fila in transpuesta:
    print(fila)