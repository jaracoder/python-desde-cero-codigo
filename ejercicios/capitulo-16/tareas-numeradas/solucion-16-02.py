import json

ARCHIVO = "tareas.json"


def cargar():
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []


def guardar(tareas):
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(tareas, archivo, indent=2, ensure_ascii=False)


def buscar(tareas, numero):
    for tarea in tareas:
        if tarea["numero"] == numero:
            return tarea
    return None


def siguiente(tareas):
    mayor = 0
    for tarea in tareas:
        if tarea["numero"] > mayor:
            mayor = tarea["numero"]
    return mayor + 1


def agregar(tareas, titulo):
    numero = siguiente(tareas)
    tareas.append(
        {"numero": numero, "titulo": titulo, "hecha": False}
    )
    print("OK", numero)


def cambiar(tareas, orden, numero):
    tarea = buscar(tareas, numero)
    if tarea is None:
        print("Error: tarea inexistente")
        return
    if orden == "hecha":
        tarea["hecha"] = True
    else:
        tareas.remove(tarea)
    print("OK")


def ver(tareas):
    if not tareas:
        print("Sin tareas")
    for tarea in tareas:
        marca = " "
        if tarea["hecha"]:
            marca = "x"
        print(f"{tarea['numero']} [{marca}] {tarea['titulo']}")


def main():
    tareas = cargar()
    cantidad = int(input())

    for _ in range(cantidad):
        partes = input().split()
        orden = partes[0]
        if orden == "añadir":
            agregar(tareas, " ".join(partes[1:]))
        elif orden == "hecha" or orden == "borrar":
            cambiar(tareas, orden, int(partes[1]))
        elif orden == "ver":
            ver(tareas)

    guardar(tareas)


main()
