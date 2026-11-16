numeros = []

cantidad = int(input("¿Cuántos números deseas ingresar? "))

for i in range(cantidad):
    num = int(input("Ingresa un número: "))
    numeros.append(num)

buscar = int(input("¿Qué número deseas buscar? "))

encontrado = False

for i in range(cantidad):
    if numeros[i] == buscar:
        print("Número encontrado en la posición:", i)
        encontrado = True
        break

if encontrado == False:
    print("El número no se encuentra en la lista.")
numeros = []

cantidad = int(input("¿Cuántos números deseas ingresar? "))

for i in range(cantidad):
    num = int(input("Ingresa un número: "))
    numeros.append(num)

numeros.sort()

buscar = int(input("¿Qué número deseas buscar? "))

inicio = 0
fin = cantidad - 1
encontrado = False

while inicio <= fin:
    medio = (inicio + fin) // 2

    if numeros[medio] == buscar:
        print("Número encontrado en la posición:", medio)
        encontrado = True
        break

    elif numeros[medio] < buscar:
        inicio = medio + 1

    else:
        fin = medio - 1

if encontrado == False:
    print("El número no se encuentra en la lista.")

print("Lista ordenada:", numeros)

print("Lista de números:", numeros)
