class Cafe:
    def __init__(self, tamano, azucar=0):
        self.tamano = tamano
        self.azucar = azucar


solo = Cafe("pequeño")
dulce = Cafe("grande", azucar=2)
print(solo.tamano, solo.azucar)
print(dulce.tamano, dulce.azucar)