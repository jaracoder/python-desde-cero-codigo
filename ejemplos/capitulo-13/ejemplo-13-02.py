print("¿Cuántos años tienes?")

try:
    edad = int(input())
    print("Gracias")
except ValueError:
    print("Eso no es un número entero")

print("Hasta luego")