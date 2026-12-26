frase = "Mañana iremos a la montaña"
cantidad = 0

for letra in frase:
    if letra == "ñ":
        cantidad += 1

print(cantidad)