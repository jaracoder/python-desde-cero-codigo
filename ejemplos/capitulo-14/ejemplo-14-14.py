# Error intencionado: este programa debe fallar
with open("total.txt", "w", encoding="utf-8") as archivo:
    archivo.write(12)