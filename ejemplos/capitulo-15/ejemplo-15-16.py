class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def saludar(self):
        return f"Soy {self.nombre}"


class Perro(Animal):
    def saludar(self):
        return super().saludar() + " y ladro"


class Gato(Animal):
    def saludar(self):
        return "..."


for animal in [Animal("Kiko"), Perro("Rex"), Gato("Michi")]:
    print(animal.saludar())