from django.core.exceptions import ValidationError
from django.utils import timezone
from rut_chile import rut_chile
import datetime

ahora = datetime.datetime.now


def anio_curso():
    return datetime.date.today().year


opciones_anio = [(r, r) for r in range(1900, anio_curso() + 1)]


def validar_mayoria_edad(fecha_nacimiento):
    dia_actual = datetime.date.today()
    edad = dia_actual.year - fecha_nacimiento.year
    if (dia_actual.month, dia_actual.day) < (
        fecha_nacimiento.month,
        fecha_nacimiento.day,
    ):
        edad -= 1
    if edad < 18:
        raise ValidationError("El empleado NO puede ser menor de edad.")


def validar_rut(rut):
    rut_valido = rut_chile.is_valid_rut(rut)
    if rut_valido == False:
        raise ValidationError("Rut inválido.")
