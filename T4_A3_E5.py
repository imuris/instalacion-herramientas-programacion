import random

numeros = []

for i in range(1000):
    num = random.randint(1, 10000)
    numeros.append(num)

numeros.sort()

buscar = random.choice(numeros)

print("Número a buscar:", buscar)
comparaciones_lineal = 0

for i in range(len(numeros)):
    comparaciones_lineal += 1

    if numeros[i] == buscar:
        posicion_lineal = i
        break

inicio = 0
fin = len(numeros) - 1
comparaciones_binaria = 0

while inicio <= fin:
    medio = (inicio + fin) // 2
    comparaciones_binaria += 1

    if numeros[medio] == buscar:
        posicion_binaria = medio
        break

    elif numeros[medio] < buscar:
        inicio = medio + 1

    else:
        fin = medio - 1

print("Búsqueda lineal:")
print("Posición:", posicion_lineal)
print("Comparaciones:", comparaciones_lineal)

print("Búsqueda binaria:")
print("Posición:", posicion_binaria)
print("Comparaciones:", comparaciones_binaria)
