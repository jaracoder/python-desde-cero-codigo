class Tarea:
    def __init__(self, texto):
        self.texto = texto
        self.hecha = False

    def completar(self):
        self.hecha = True


tarea = Tarea("Comprar pan")
tarea.completar()
print(tarea.texto, tarea.hecha)