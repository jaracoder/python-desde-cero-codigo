# Error intencionado: este programa debe fallar
try:
    personas = int("0")
    print(12 / personas)
except ValueError:
    print("Eso no es un número entero")