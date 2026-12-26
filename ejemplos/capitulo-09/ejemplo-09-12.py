visitas = ["Ana", "Luis", "Ana", "Eva", "Ana"]
vistas = set()

for persona in visitas:
    if persona not in vistas:
        print(persona)
        vistas.add(persona)