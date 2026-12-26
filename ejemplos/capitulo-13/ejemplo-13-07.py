precios = {"pan": 1.2, "leche": 0.9}

try:
    producto = input()
    cantidad = int(input())
    print(f"{precios[producto] * cantidad:.2f}")
except KeyError:
    print("No vendemos ese producto")
except ValueError:
    print("La cantidad no es un número entero")