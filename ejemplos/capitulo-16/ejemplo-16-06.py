# mis_tareas.py
tareas = []
print("Órdenes: añadir, ver, salir")

while True:
    partes = input("> ").split()
    orden = partes[0]
    resto = " ".join(partes[1:])

    if orden == "salir":
        break
    elif orden == "añadir":
        tareas.append({"texto": resto, "hecha": False})
        print("Añadida:", resto)
    elif orden == "ver":
        for indice, tarea in enumerate(tareas):
            marca = " "
            if tarea["hecha"]:
                marca = "x"
            print(f"{indice + 1}. [{marca}] {tarea['texto']}")

print("Hasta luego")