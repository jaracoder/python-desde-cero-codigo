try:
    edad = int(input())
except ValueError:
    print("Eso no es un número entero")
else:
    print(f"El año que viene cumplirás {edad + 1}")