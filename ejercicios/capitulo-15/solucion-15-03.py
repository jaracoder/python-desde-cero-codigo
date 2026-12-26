class Cuenta:
    def __init__(self):
        self.saldo = 0
        self.movimientos = 0

    def ingresar(self, importe):
        if importe <= 0:
            raise ValueError("importe no válido")
        self.saldo += importe
        self.movimientos += 1

    def retirar(self, importe):
        if importe <= 0:
            raise ValueError("importe no válido")
        if importe > self.saldo:
            raise ValueError("saldo insuficiente")
        self.saldo -= importe
        self.movimientos += 1


cuenta = Cuenta()
cantidad = int(input())

for _ in range(cantidad):
    orden, importe = input().split()
    try:
        if orden == "ingresar":
            cuenta.ingresar(int(importe))
        else:
            cuenta.retirar(int(importe))
    except ValueError as error:
        print(f"Error: {error}")
    else:
        print(f"Saldo: {cuenta.saldo}")

print(f"Saldo final: {cuenta.saldo}")
print(f"Movimientos: {cuenta.movimientos}")
