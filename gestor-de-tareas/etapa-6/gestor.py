# gestor.py
"""Funciones para trabajar con una lista de tareas."""
import json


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