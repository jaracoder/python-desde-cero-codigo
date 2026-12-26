edad = int(input())

if edad < 12:
    precio = 0
elif edad < 65:
    precio = 9
else:
    precio = 5

print(precio)