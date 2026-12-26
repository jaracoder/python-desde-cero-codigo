def cambiar_letra(texto, posicion, letra):
    return texto[:posicion] + letra + texto[posicion + 1:]


palabra = "casa"
print(cambiar_letra(palabra, 2, "m"))
print(palabra)