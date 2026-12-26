def apuntar(producto, compra=None):
    if compra is None:
        compra = []
    compra.append(producto)
    return compra


print(apuntar("pan"))
print(apuntar("leche"))