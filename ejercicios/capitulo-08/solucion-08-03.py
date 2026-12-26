frase = input()

letras = []
for palabra in frase.split():
    letras.append(palabra[0].upper())

print("".join(letras))
