receta = {"huevos", "patatas", "sal", "cebolla"}
en_casa = {"huevos", "sal", "aceite"}

print(sorted(receta - en_casa))
print(sorted(en_casa - receta))
print(sorted(receta ^ en_casa))