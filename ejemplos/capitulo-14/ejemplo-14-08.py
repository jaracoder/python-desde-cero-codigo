with open("notas.txt", "r", encoding="utf-8") as archivo:
    for indice, linea in enumerate(archivo):
        texto = linea.rstrip("\n")
        print(f"{indice + 1}. {texto}")