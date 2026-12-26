with open("compra.txt", "r", encoding="utf-8") as archivo:
    contenido = archivo.read()

contenido = contenido.replace("leche", "yogur")

with open("compra.txt", "w", encoding="utf-8") as archivo:
    archivo.write(contenido)