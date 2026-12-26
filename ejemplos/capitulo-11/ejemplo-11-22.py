IVA = 0.21


def con_iva(precio):
    return precio * (1 + IVA)


print(f"{con_iva(10):.2f}")