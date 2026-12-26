def completar(tarea):
    tarea["hecha"] = True


tarea = {"texto": "Comprar pan", "hecha": False}
completar(tarea)
print(tarea["texto"], tarea["hecha"])