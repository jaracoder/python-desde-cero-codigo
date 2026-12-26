class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def __str__(self):
        return self.nombre


class Perro(Animal):
    def __init__(self, nombre, raza):
        super().__init__(nombre)
        self.raza = raza

    def saludar(self):
        return f"{self.nombre} dice guau"


toby = Perro("Toby", "galgo")
print(toby)
print(toby.saludar())