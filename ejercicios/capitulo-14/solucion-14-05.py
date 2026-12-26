import json

nombre = input()
edad = int(input())
estudiante = input() == "1"

ficha = {"nombre": nombre, "edad": edad, "estudiante": estudiante}

print(json.dumps(ficha, ensure_ascii=False))
