def aprobado(nota):
    return nota >= 5


casos = [(4.9, False), (5, True), (5.1, True), (0, False)]
fallos = 0

for nota, esperado in casos:
    obtenido = aprobado(nota)
    if obtenido != esperado:
        print(f"Fallo con {nota}: {obtenido}")
        fallos += 1

print(f"{len(casos)} casos, {fallos} fallos")