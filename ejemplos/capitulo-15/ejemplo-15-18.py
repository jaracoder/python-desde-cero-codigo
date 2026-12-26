class Libro:
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.paginas = paginas

    def __str__(self):
        return f"{self.titulo} ({self.paginas} págs.)"


libro = Libro("Emma", 474)
print(libro)
print(f"Estoy leyendo {libro}")