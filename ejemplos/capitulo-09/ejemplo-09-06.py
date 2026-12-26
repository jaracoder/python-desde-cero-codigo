productos = [(3.5, "queso"), (1.2, "pan"), (2.0, "leche")]
productos.sort()

for precio, nombre in productos:
    print(f"{nombre}: {precio:.2f} €")