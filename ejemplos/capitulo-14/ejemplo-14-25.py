import json

texto = '{"nombre": "Té", "precio": 1.2, "frío": false}'
producto = json.loads(texto)
print(producto)
print(producto["precio"] * 2)