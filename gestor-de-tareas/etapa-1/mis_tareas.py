# mis_tareas.py
tareas = [
    {"texto": "Comprar pan", "hecha": True},
    {"texto": "Llamar a Eva", "hecha": False},
]

for indice, tarea in enumerate(tareas):
    marca = " "
    if tarea["hecha"]:
        marca = "x"
    print(f"{indice + 1}. [{marca}] {tarea['texto']}")