class Rectangulo:
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto

    def area(self):
        return self.ancho * self.alto

    def escalar(self, factor):
        self.ancho *= factor
        self.alto *= factor


mesa = Rectangulo(4, 3)
mesa.escalar(2)
print(mesa.ancho, mesa.alto)
print(mesa.area())