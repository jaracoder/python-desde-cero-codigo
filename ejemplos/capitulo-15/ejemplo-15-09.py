class Entrada:
    precio = 8

    def __init__(self, pelicula):
        self.pelicula = pelicula


lunes = Entrada("Tierra")
martes = Entrada("Mar")
Entrada.precio = 9
print(lunes.precio, martes.precio)

lunes.precio = 5
print(lunes.precio, martes.precio)