class Billete:
    def __init__(self, destino, precio):
        if precio < 0:
            raise ValueError("El precio no puede ser negativo")
        self.destino = destino
        self.precio = precio


try:
    billete = Billete("Lugo", -5)
except ValueError as error:
    print("Aviso:", error)