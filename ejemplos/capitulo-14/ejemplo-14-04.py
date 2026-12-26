try:
    with open("recetas.txt", "r", encoding="utf-8") as archivo:
        print(archivo.read())
except FileNotFoundError:
    print("Todavía no hay recetas")