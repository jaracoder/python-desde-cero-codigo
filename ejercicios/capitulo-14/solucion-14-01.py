with open("output.txt", "w", encoding="utf-8") as archivo:
    linea = input()
    while linea != "":
        archivo.write(linea + "\n")
        linea = input()
