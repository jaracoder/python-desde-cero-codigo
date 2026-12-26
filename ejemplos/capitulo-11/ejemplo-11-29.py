def quitar_primera(cola):
    cola.pop(0)
    return cola


clientes = ["Ana", "Luis", "Eva"]
resto = quitar_primera(clientes)
print(resto)
print(clientes)