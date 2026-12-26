# Error intencionado: este programa debe fallar
with open("recetas.txt", "r", encoding="utf-8") as archivo:
    print(archivo.read())