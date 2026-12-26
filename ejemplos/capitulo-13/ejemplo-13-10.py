def rebajar(precio, descuento):
    if descuento < 0 or descuento > 100:
        raise ValueError("El descuento va de 0 a 100")
    return precio * (1 - descuento / 100)


try:
    print(rebajar(80, 250))
except ValueError as error:
    print(f"No se puede aplicar: {error}")