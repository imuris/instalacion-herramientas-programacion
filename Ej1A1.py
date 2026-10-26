parciales = float(input("Ingresa la calificacion de parciales: "))
proyecto = float(input("Ingresa la calificacion del proyecto: "))
examen = float(input("Ingresa la calificacion del examen final: "))

if (0 <= parciales <= 100 and
    0 <= proyecto <= 100 and
    0 <= examen <= 100):

    final = (parciales * 0.40) + (proyecto * 0.30) + (examen * 0.30)

    print(f"Calificacion final: {final:.2f}")
else:
    print("Error: las calificaciones deben estar entre 0 y 100.")
