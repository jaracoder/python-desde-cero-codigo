tareas = [
    {"texto": "Regar", "minutos": 10},
    {"texto": "Cocinar", "minutos": 45},
    {"texto": "Barrer", "minutos": 15},
]
total = 0
cortas = []

for tarea in tareas:
    total += tarea["minutos"]
    if tarea["minutos"] <= 15:
        cortas.append(tarea["texto"])

print(total)
print(cortas)