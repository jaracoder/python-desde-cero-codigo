class Equipo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.jugadoras = []


rojo = Equipo("Rojo")
azul = Equipo("Azul")
rojo.jugadoras.append("Ana")
print(rojo.jugadoras, azul.jugadoras)