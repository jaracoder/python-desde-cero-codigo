import random

random.seed(5)
cantidad = int(input())
tiradas = []

for _ in range(cantidad):
    tiradas.append(random.randint(1, 6))

print(*tiradas)
print(f"Suma: {sum(tiradas)}")
