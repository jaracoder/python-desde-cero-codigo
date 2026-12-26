class Empleado:
    def __init__(self, nombre, base):
        self.nombre = nombre
        self.base = base

    def salario(self):
        return self.base


class Gerente(Empleado):
    def __init__(self, nombre, base, bono):
        super().__init__(nombre, base)
        self.bono = bono

    def salario(self):
        return super().salario() + self.bono


class Vendedor(Empleado):
    def __init__(self, nombre, base, ventas):
        super().__init__(nombre, base)
        self.ventas = ventas

    def salario(self):
        return super().salario() + self.ventas // 10


plantilla = []
cantidad = int(input())

for _ in range(cantidad):
    tipo, nombre, base, extra = input().split()
    if tipo == "gerente":
        plantilla.append(Gerente(nombre, int(base), int(extra)))
    elif tipo == "vendedor":
        plantilla.append(Vendedor(nombre, int(base), int(extra)))
    else:
        plantilla.append(Empleado(nombre, int(base)))

total = 0

for empleado in plantilla:
    print(f"{empleado.nombre}: {empleado.salario()}")
    total += empleado.salario()

print(f"Nómina total: {total}")
