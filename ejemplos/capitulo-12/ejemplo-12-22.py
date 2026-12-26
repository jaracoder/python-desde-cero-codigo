import math

for nombre in dir(math):
    if nombre.startswith("f"):
        print(nombre)