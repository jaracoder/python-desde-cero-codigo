total = 0

with open("gastos.txt", "r", encoding="utf-8") as archivo:
    for indice, linea in enumerate(archivo):
        try:
            concepto, importe = linea.split()
            total += float(importe)
        except ValueError:
            print(f"Línea {indice + 1} no válida")

print(f"Total: {total:.2f}")