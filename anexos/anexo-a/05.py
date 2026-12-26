def leer_edad(texto):
    edad = int(texto)
    if edad < 0:
        raise ValueError("La edad no puede ser negativa")
    return edad


try:
    edad = leer_edad("-3")
except ValueError as error:
    print("Aviso:", error)
else:
    print("Edad:", edad)
finally:
    print("Fin")

assert leer_edad("30") == 30