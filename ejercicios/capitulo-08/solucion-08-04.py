datos = input().split()
posiciones = int(input())

if datos:
    corte = len(datos) - posiciones % len(datos)
    datos = datos[corte:] + datos[:corte]

print(" ".join(datos))
