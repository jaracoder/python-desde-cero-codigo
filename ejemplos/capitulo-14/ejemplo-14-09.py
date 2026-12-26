with open("notas.txt", "r", encoding="utf-8") as archivo:
    contenido = archivo.read()

print(contenido.count("\n"))
print("Eva" in contenido)