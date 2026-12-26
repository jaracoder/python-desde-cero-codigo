def sumar_punto(marcador, nombre):
    marcador[nombre] = marcador.get(nombre, 0) + 1


def resumen(marcador):
    lineas = []
    for nombre in sorted(marcador):
        lineas.append(f"{nombre}: {marcador[nombre]}")
    return lineas


def main():
    marcador = {}
    for _ in range(int(input())):
        partes = input().split()
        if partes[0] == "punto":
            sumar_punto(marcador, partes[1])
        elif partes[0] == "ver":
            for linea in resumen(marcador):
                print(linea)


main()