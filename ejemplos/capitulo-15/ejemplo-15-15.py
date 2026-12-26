class Animal:
    def __init__(self, nombre):
        self.nombre = nombre


class Gato(Animal):
    def __init__(self, nombre, vidas):
        super().__init__(nombre)
        self.vidas = vidas


michi = Gato("Michi", 7)
print(michi.nombre, michi.vidas)