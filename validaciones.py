import re


# Comprueba si una persona puede votar
def puede_votar(edad):
    return edad >= 18


# Comprueba si un texto es palindromo
def es_palindromo(texto):
    texto = texto.replace(" ", "").lower()
    return texto == texto[::-1]


# Comprueba si un correo tiene un formato basico valido
def es_email_valido(email):
    patron = r"^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$"
    return re.match(patron, email) is not None
