# Error intencionado: este programa debe fallar
with open("notas.txt", "r", encoding="utf-8") as archivo:
    print("Abierto")

print(archivo.read())