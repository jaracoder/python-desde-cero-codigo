# mis_tareas.py
"""Gestor de tareas para la terminal."""
import gestor

ARCHIVO = "tareas.json"


def mostrar(lineas):
    """Muestra las líneas, o un aviso si no hay ninguna."""
    if not lineas:
        print("No hay tareas")
    for linea in lineas:
        print(linea)


def ejecutar(tareas, orden, resto):
    """Cumple una orden. Lanza ValueError si no es válida."""
    if orden == "añadir":
        gestor.agregar(tareas, resto)
        print("Añadida:", resto)
    elif orden == "ver":
        mostrar(gestor.buscar(tareas, ""))
    elif orden == "hecha":
        print("Hecha:", gestor.completar(tareas, resto))
    elif orden == "borrar":
        print("Borrada:", gestor.borrar(tareas, resto))
    elif orden == "buscar":
        mostrar(gestor.buscar(tareas, resto))
    else:
        raise ValueError(f"No conozco la orden {orden}")


def main():
    try:
        tareas = gestor.cargar(ARCHIVO)
    except ValueError as error:
        print(f"No puedo leer {ARCHIVO}: {error}")
        print("Corrige el archivo o cámbiale el nombre")
        return

    print("Órdenes: añadir, ver, hecha, borrar, buscar, salir")

    while True:
        partes = input("> ").split()
        if not partes:
            continue
        orden = partes[0].lower()
        if orden == "salir":
            break
        try:
            ejecutar(tareas, orden, " ".join(partes[1:]))
            gestor.guardar(tareas, ARCHIVO)
        except ValueError as error:
            print("Aviso:", error)

    print("Hasta luego")


if __name__ == "__main__":
    main()