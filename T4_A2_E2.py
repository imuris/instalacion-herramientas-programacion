numeros = []
suma = 0

for i in range(5):
    num = int(input("Ingresa un número entero: "))
    numeros.append(num)

for num in numeros:
    suma += num

print("Lista de números:", numeros)
print("La suma total es:", suma)