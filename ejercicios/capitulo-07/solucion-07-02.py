texto = input().lower()

for vocal in "aeiou":
    print(f"{vocal}: {texto.count(vocal)}")
