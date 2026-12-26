peso = float(input())

if peso <= 1:
    precio = 5
elif peso <= 5:
    precio = 8.5
elif peso <= 20:
    precio = 15
else:
    precio = 15 + (peso - 20) * 0.75

print(f"Precio: {precio:.2f}")
