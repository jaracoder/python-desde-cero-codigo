gasto = input()

with open("gastos.txt", "a", encoding="utf-8") as archivo:
    archivo.write(gasto + "\n")