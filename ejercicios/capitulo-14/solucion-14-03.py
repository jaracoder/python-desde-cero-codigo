with open("text.txt", "r", encoding="utf-8") as archivo:
    contenido = archivo.read()

print(len(contenido.split()))
