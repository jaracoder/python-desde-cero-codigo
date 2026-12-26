import json


def cargar(nombre):
    """Devuelve la lista guardada, o una vacía si no hay archivo."""
    try:
        with open(nombre, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []


with open("roto.json", "w", encoding="utf-8") as archivo:
    archivo.write('["pan", "leche"')

print(cargar("nuevo.json"))

try:
    print(cargar("roto.json"))
except json.JSONDecodeError as error:
    print("Archivo dañado:", error)