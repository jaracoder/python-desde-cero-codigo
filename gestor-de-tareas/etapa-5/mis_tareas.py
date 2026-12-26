# mis_tareas.py
import json

ARCHIVO = "tareas.json"


def es_tarea(dato):
    """Dice si un dato tiene la forma de una tarea."""
    if type(dato) != dict:
        return False
    texto_correcto = type(dato.get("texto")) == str
    estado_correcto = type(dato.get("hecha")) == bool
    return texto_correcto and estado_correcto


def cargar(nombre):
    """Devuelve las tareas guardadas, o una lista vacía."""
    try:
        with open(nombre, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
    except FileNotFoundError:
        return []
    if type(datos) != list:
        raise ValueError("no contiene una lista")
    for dato in datos:
        if not es_tarea(dato):
            raise ValueError("hay una tarea incorrecta")
    return datos


def guardar(tareas, nombre):
    """Escribe todas las tareas en el archivo."""
    with open(nombre, "w", encoding="utf-8") as archivo:
        json.dump(tareas, archivo, indent=2, ensure_ascii=False)


def formato(numero, tarea):
    """Devuelve la línea que representa una tarea."""
    marca = " "
    if tarea["hecha"]:
        marca = "x"
    return f"{numero}. [{marca}] {tarea['texto']}"


def indice_de(tareas, numero):
    """Convierte el número escrito en un índice de la lista."""
    if not numero.isdecimal():
        raise ValueError("Escribe el número de una tarea")
    if not 1 <= int(numero) <= len(tareas):
        raise ValueError(f"No hay ninguna tarea {numero}")
    return int(numero) - 1


def agregar(tareas, texto):
    """Añade una tarea pendiente al final."""
    if texto == "":
        raise ValueError("Falta el texto de la tarea")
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
    """Cumple una orden. Lanza ValueError si no es válida."""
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
    else:
        raise ValueError(f"No conozco la orden {orden}")


def main():
    try:
        tareas = cargar(ARCHIVO)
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
            guardar(tareas, ARCHIVO)
        except ValueError as error:
            print("Aviso:", error)

    print("Hasta luego")


if __name__ == "__main__":
    main()