import math


# Calcula el area de un circulo
def area_circulo(radio):
    return math.pi * radio ** 2


# Calcula el perimetro de un circulo
def perimetro_circulo(radio):
    return 2 * math.pi * radio


# Comprueba si un numero es primo
def es_primo(n):
    if n < 2:
        return False

    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False

    return True


# Calcula el factorial de un numero
def factorial(n):
    if n < 0:
        raise ValueError("No se acepta un numero negativo")

    return math.factorial(n)
