matriz1 = []
matriz2 = []
resultado = []

print("Ingresa los valores de la primera matriz:")

for i in range(2):
    fila = []
    for j in range(2):
        num = int(input("Ingresa un número: "))
        fila.append(num)
    matriz1.append(fila)

print("Ingresa los valores de la segunda matriz:")

for i in range(2):
    fila = []
    for j in range(2):
        num = int(input("Ingresa un número: "))
        fila.append(num)
    matriz2.append(fila)

for i in range(2):
    fila = []
    for j in range(2):
        suma = matriz1[i][j] + matriz2[i][j]
        fila.append(suma)
    resultado.append(fila)

print("Matriz resultante:")

for fila in resultado:
    print(fila)