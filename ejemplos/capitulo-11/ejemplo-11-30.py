def apuntar(producto, compra=[]):
    compra.append(producto)
    return compra


print(apuntar("pan"))
print(apuntar("leche"))