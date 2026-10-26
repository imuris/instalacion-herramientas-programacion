calificacion = float(input("Ingresa tu calificacion (0-100): "))

if calificacion < 0 or calificacion > 100:
    print("Calificacion no valida.")
elif calificacion >= 90:
    print("Calificacion: A")
elif calificacion >= 80:
    print("Calificacion: B")
elif calificacion >= 70:
    print("Calificacion: C")
elif calificacion >= 60:
    print("Calificacion: D")
else:
    print("Calificacion: F")
