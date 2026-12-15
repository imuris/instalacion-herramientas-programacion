from datetime import datetime, timedelta
import calendar
import re


def fecha_semana_despues(fecha_str):
    fecha = datetime.strptime(fecha_str, "%d-%m-%Y")
    nueva_fecha = fecha + timedelta(days=7)
    return nueva_fecha.strftime("%d-%m-%Y")


def fecha_mes_antes(fecha_str):
    fecha = datetime.strptime(fecha_str, "%d-%m-%Y")

    mes = fecha.month - 1
    anio = fecha.year

    if mes == 0:
        mes = 12
        anio -= 1

    ultimo_dia = calendar.monthrange(anio, mes)[1]
    dia = min(fecha.day, ultimo_dia)

    nueva_fecha = fecha.replace(
        year=anio,
        month=mes,
        day=dia
    )

    return nueva_fecha.strftime("%d-%m-%Y")


def comparar_cadenas(cad1, cad2):
    return (
        len(cad1) == len(cad2),
        cad1 == cad2,
        cad1.lower() == cad2.lower()
    )


def contar_palabra(texto, palabra):
    patron = r"\b" + re.escape(palabra) + r"\b"
    coincidencias = re.findall(
        patron, texto, flags=re.IGNORECASE
    )
    return len(coincidencias)


def nombre_mayusculas(nombre):
    return nombre.upper()
