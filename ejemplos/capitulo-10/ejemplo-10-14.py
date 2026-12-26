nombres = ["Ana", "Luis", "Alba", "Eva"]
grupos = {}

for nombre in nombres:
    inicial = nombre[0]
    if inicial not in grupos:
        grupos[inicial] = []
    grupos[inicial].append(nombre)

print(grupos)