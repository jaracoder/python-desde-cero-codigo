# Error intencionado: este programa debe fallar
def aprobado(nota):
    return nota > 5


assert aprobado(8)
assert not aprobado(3)
assert aprobado(5), "Con un 5 se aprueba"