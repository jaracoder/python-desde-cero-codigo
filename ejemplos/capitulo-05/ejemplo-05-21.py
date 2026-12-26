edad = int(input())
licencia = input()

if edad >= 18:
    if licencia == "sí":
        print("Puedes alquilar el coche")
    else:
        print("Necesitas una licencia")
else:
    print("Tienes que ser mayor de edad")