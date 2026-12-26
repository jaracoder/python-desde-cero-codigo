frase = "nos vemos el lunes"
sin_espacios = ""

for caracter in frase:
    if caracter != " ":
        sin_espacios += caracter

print(sin_espacios)