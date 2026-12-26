def con_iva(precio):
    """Devuelve el precio con el 21 % de IVA."""
    return precio * 1.21


print(f"{con_iva(10):.2f}")