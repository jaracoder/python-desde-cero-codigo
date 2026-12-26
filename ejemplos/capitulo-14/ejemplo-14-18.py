total = 0

with open("gastos.txt", "r", encoding="utf-8") as archivo:
    for linea in archivo:
        concepto, importe = linea.split()
        total += float(importe)

print(f"Total: {total:.2f}")