compra = ["pan", "leche", "fruta"]

with open("compra.txt", "w", encoding="utf-8") as archivo:
    for producto in compra:
        archivo.write(producto + "\n")