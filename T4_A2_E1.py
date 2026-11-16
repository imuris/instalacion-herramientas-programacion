numeros = []
pares = 0
impares = 0

for i in range(10):
    num = int(input("Ingresa un número entero: "))
    numeros.append(num)

for num in numeros:
    if num % 2 == 0:
        pares += 1
    else:
        impares += 1

print("Lista de números:", numeros)
print("Cantidad de números pares:", pares)
print("Cantidad de números impares:", impares)