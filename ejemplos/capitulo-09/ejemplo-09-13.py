receta = {"huevos", "patatas", "sal", "cebolla"}
en_casa = {"huevos", "sal", "aceite"}

print("Ya tienes:", sorted(receta & en_casa))
print("Te falta:", sorted(receta - en_casa))
print("Entre los dos:", sorted(receta | en_casa))