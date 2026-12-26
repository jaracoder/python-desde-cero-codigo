import json

with open("persona.json", "r", encoding="utf-8") as archivo:
    persona = json.load(archivo)

print(f"Nombre: {persona['nombre']}")
print(f"Edad: {persona['edad']}")
print(f"Aficiones: {len(persona['aficiones'])}")
