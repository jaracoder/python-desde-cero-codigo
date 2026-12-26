class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def comer(self):
        print(f"{self.nombre} está comiendo")


class Perro(Animal):
    def ladrar(self):
        print("¡Guau!")


rex = Perro("Rex")
rex.comer()
rex.ladrar()