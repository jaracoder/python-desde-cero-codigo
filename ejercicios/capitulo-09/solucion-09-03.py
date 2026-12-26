texto = input()
letras = set()

for caracter in texto.lower():
    if caracter.isalpha():
        letras.add(caracter)

print(len(letras))
