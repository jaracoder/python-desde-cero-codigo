def agregar(agenda, nombre, telefono):
    if nombre in agenda:
        print(f"Actualizado: {nombre}")
    else:
        print(f"Añadido: {nombre}")
    agenda[nombre] = telefono


def buscar(agenda, nombre):
    if nombre in agenda:
        print(f"{nombre}: {agenda[nombre]}")
    else:
        print(f"No encontrado: {nombre}")


def borrar(agenda, nombre):
    if nombre in agenda:
        del agenda[nombre]
        print(f"Eliminado: {nombre}")
    else:
        print(f"No encontrado: {nombre}")


def listar(agenda):
    if not agenda:
        print("Agenda vacía")
    for nombre in sorted(agenda):
        print(f"{nombre}: {agenda[nombre]}")


def main():
    agenda = {}
    cantidad = int(input())

    for _ in range(cantidad):
        partes = input().split()
        orden = partes[0]
        if orden == "añadir":
            agregar(agenda, partes[1], partes[2])
        elif orden == "buscar":
            buscar(agenda, partes[1])
        elif orden == "borrar":
            borrar(agenda, partes[1])
        elif orden == "listar":
            listar(agenda)

    print(f"Contactos: {len(agenda)}")


main()
