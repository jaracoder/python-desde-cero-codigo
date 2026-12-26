# Error intencionado: este programa debe fallar
class Billete:
    def __init__(self, destino, precio):
        self.destino = destino
        self.precio = precio


billete = Billete("Lugo")