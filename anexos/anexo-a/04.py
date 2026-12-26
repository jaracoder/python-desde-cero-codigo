def saludar(nombre, saludo="Hola"):
    """Devuelve un saludo."""
    return f"{saludo}, {nombre}"


print(saludar("Ana"))
print(saludar("Luis", saludo="Buenas"))