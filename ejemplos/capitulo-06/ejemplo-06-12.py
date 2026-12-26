while True:
    edad = int(input())
    if 0 <= edad <= 120:
        break
    print("Escribe una edad entre 0 y 120")

print("Edad guardada:", edad)