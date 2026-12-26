class Perro:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def ladrar(self):
        print(f"¡{self.nombre} dice guau!")


rex = Perro("Rex", 3)
luna = Perro("Luna", 5)
print(rex.nombre)
luna.ladrar()