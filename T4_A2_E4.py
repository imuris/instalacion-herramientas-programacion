numeros = []

for i in range(6):
    num = int(input("Ingresa un número entero: "))
    numeros.append(num)

numeros.reverse()

print("Lista invertida:", numeros)