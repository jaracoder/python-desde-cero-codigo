class Libro:
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.paginas = paginas


class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar(self, libro):
        self.libros.append(libro)

    def __len__(self):
        return len(self.libros)

    def paginas(self):
        total = 0
        for libro in self.libros:
            total += libro.paginas
        return total


mia = Biblioteca()
mia.agregar(Libro("Emma", 474))
mia.agregar(Libro("Dune", 412))
print(len(mia), mia.paginas())