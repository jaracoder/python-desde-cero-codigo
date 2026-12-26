cantidad = int(input())
valores = set()

for _ in range(cantidad):
    valores.add(int(input()))

print(*sorted(valores))
print(f"Valores únicos: {len(valores)}")
