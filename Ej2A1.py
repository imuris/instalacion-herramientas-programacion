edad = int(input("Ingresa tu edad: "))

if edad < 0 or edad > 120:
    print("Edad no valida.")
elif edad >= 18:
    print("Puedes votar.")
else:
    print("No puedes votar porque eres menor de edad.")
