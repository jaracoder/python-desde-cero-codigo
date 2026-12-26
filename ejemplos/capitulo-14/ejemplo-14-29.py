import json

with open("platos.json", "r", encoding="utf-8") as archivo:
    platos = json.load(archivo)

platos[0]["minutos"] = 25
platos.append({"nombre": "Pan", "minutos": 90})

with open("platos.json", "w", encoding="utf-8") as archivo:
    json.dump(platos, archivo, indent=2, ensure_ascii=False)

for plato in platos:
    print(f"{plato['nombre']}: {plato['minutos']} min")