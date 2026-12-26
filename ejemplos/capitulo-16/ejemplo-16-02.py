def sumar_punto(marcador, nombre):
    marcador[nombre] = marcador.get(nombre, 0) + 1


def resumen(marcador):
    lineas = []
    for nombre in sorted(marcador):
        lineas.append(f"{nombre}: {marcador[nombre]}")
    return lineas


prueba = {}
assert resumen(prueba) == []
sumar_punto(prueba, "Ana")
sumar_punto(prueba, "Ana")
sumar_punto(prueba, "Luis")
assert resumen(prueba) == ["Ana: 2", "Luis: 1"]
print("Pruebas correctas")