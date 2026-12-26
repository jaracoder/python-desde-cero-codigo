tareas = [
    {"texto": "Regar", "minutos": 10},
    {"texto": "Cocinar", "minutos": 45},
    {"texto": "Barrer", "minutos": 15},
]
print(tareas[1]["texto"])

for tarea in tareas:
    print(f"{tarea['texto']}: {tarea['minutos']} min")