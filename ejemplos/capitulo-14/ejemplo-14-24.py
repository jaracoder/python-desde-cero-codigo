import json

producto = {"nombre": "Té", "precio": 1.2, "frío": False}
texto = json.dumps(producto, ensure_ascii=False)
print(texto)
print(type(texto))