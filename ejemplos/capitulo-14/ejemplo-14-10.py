with open("notas.txt", "r", encoding="utf-8") as archivo:
    lineas = archivo.read().splitlines()

with open("notas.txt", "r", encoding="utf-8") as archivo:
    con_saltos = archivo.readlines()

print(lineas[0:2])
print(con_saltos[0:2])