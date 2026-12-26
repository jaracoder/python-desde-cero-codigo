import json

platos = [
    {"nombre": "Sopa", "minutos": 30},
    {"nombre": "Ñoquis", "minutos": 20},
]

with open("platos.json", "w", encoding="utf-8") as archivo:
    json.dump(platos, archivo, indent=2, ensure_ascii=False)