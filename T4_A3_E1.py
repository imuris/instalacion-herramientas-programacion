numeros = []

cantidad = int(input("¿Cuántos números deseas ingresar? "))

for i in range(cantidad):
    num = int(input("Ingresa un número: "))
    numeros.append(num)

for i in range(cantidad):
    for j in range(cantidad - 1):
        if numeros[j] > numeros[j + 1]:
            temporal = numeros[j]
            numeros[j] = numeros[j + 1]
            numeros[j + 1] = temporal

print("Lista ordenada de forma ascendente:", numeros)
