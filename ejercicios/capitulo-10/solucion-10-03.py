precios = {"café": 1.50, "té": 1.20, "batido": 2.00, "tostada": 3.50}

cantidad = int(input())
total = 0

for _ in range(cantidad):
    producto = input()
    if producto in precios:
        total += precios[producto]
    else:
        print(f"Producto desconocido: {producto}")

print(f"Total: {total:.2f}")
