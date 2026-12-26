def consultar(lista, indice):
    try:
        return lista[indice]
    except IndexError:
        return None
    finally:
        print("Consulta terminada")


print(consultar(["pan", "leche"], 1))
print(consultar(["pan", "leche"], 5))