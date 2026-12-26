with open("notas.txt", "r", encoding="utf-8") as archivo:
    primera = archivo.read()
    segunda = archivo.read()

print(len(primera), len(segunda))