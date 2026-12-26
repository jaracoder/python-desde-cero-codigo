from collections import defaultdict

grupos = defaultdict(list)

for nombre in ["Ana", "Luis", "Alba"]:
    grupos[nombre[0]].append(nombre)

print(grupos["A"])
print(grupos["L"])