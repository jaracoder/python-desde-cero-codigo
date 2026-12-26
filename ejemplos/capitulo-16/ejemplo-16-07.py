# mis_tareas.py
def formato(numero, tarea):
    """Devuelve la línea que representa una tarea."""
    marca = " "
    if tarea["hecha"]:
        marca = "x"
    return f"{numero}. [{marca}] {tarea['texto']}"


def indice_de(tareas, numero):
    """Convierte el número escrito en un índice de la lista."""
    return int(numero) - 1


def agregar(tareas, texto):
    """Añade una tarea pendiente al final."""
    tareas.append({"texto": texto, "hecha": False})


def completar(tareas, numero):
    """Marca una tarea como hecha y devuelve su texto."""
    tarea = tareas[indice_de(tareas, numero)]
    tarea["hecha"] = True
    return tarea["texto"]


def borrar(tareas, numero):
    """Quita una tarea y devuelve su texto."""
    tarea = tareas.pop(indice_de(tareas, numero))
    return tarea["texto"]


def buscar(tareas, texto):
    """Devuelve las líneas de las tareas que contienen el texto."""
    lineas = []
    for indice, tarea in enumerate(tareas):
        if texto.lower() in tarea["texto"].lower():
            lineas.append(formato(indice + 1, tarea))
    return lineas


def mostrar(lineas):
    """Muestra las líneas, o un aviso si no hay ninguna."""
    if not lineas:
        print("No hay tareas")
    for linea in lineas:
        print(linea)


def ejecutar(tareas, orden, resto):
    """Cumple una orden."""
    if orden == "añadir":
        agregar(tareas, resto)
        print("Añadida:", resto)
    elif orden == "ver":
        mostrar(buscar(tareas, ""))
    elif orden == "hecha":
        print("Hecha:", completar(tareas, resto))
    elif orden == "borrar":
        print("Borrada:", borrar(tareas, resto))
    elif orden == "buscar":
        mostrar(buscar(tareas, resto))


def main():
    tareas = []
    print("Órdenes: añadir, ver, hecha, borrar, buscar, salir")

    while True:
        partes = input("> ").split()
        orden = partes[0]
        if orden == "salir":
            break
        ejecutar(tareas, orden, " ".join(partes[1:]))

    print("Hasta luego")


if __name__ == "__main__":
    main()