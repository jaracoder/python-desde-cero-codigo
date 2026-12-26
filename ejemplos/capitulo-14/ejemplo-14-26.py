import json

original = {1: (3, 4)}
copia = json.loads(json.dumps(original))
print(copia)