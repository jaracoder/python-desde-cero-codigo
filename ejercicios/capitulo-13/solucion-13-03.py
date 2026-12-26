while True:
    texto = input()
    try:
        numero = int(texto)
    except ValueError:
        print("Inténtalo de nuevo")
        continue
    if 1 <= numero <= 10:
        break
    print("Inténtalo de nuevo")

print(f"Has elegido {numero}")
