mensaje = "Mesa 12, a las 9"

for caracter in mensaje:
    if caracter.isdigit():
        print("*", end="")
    else:
        print(caracter, end="")
print()