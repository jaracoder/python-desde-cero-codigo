import json

with open("notas.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Comprar pan\n")

with open("notas.txt", "r", encoding="utf-8") as archivo:
    for linea in archivo:
        print(linea.rstrip("\n"))

with open("datos.json", "w", encoding="utf-8") as archivo:
    json.dump([1, 2], archivo)

with open("datos.json", "r", encoding="utf-8") as archivo:
    print(json.load(archivo))