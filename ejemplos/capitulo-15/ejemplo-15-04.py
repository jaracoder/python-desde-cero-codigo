class Perro:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad


rex = Perro("Rex", 3)
luna = Perro("Luna", 5)
rex.edad = 4
print(rex.edad, luna.edad)