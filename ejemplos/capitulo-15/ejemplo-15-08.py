# Error intencionado: este programa debe fallar
class Perro:
    def __init__(self, nombre):
        self.nombre = nombre


rex = Perro("Rex")
print(rex.edad)