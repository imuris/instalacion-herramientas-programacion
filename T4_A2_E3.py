numeros = []

for i in range(8):
    num = int(input("Ingresa un número entero: "))
    numeros.append(num)

mayor = numeros[0]
menor = numeros[0]

for num in numeros:
    if num > mayor:
        mayor = num

    if num < menor:
        menor = num

print("Lista de números:", numeros)
print("El número mayor es:", mayor)
print("El número menor es:", menor)