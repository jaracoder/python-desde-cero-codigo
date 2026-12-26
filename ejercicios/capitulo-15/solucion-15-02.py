class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

    def __str__(self):
        return f"¡Hola! Me llamo {self.nombre}"


personas = []

for _ in range(3):
    personas.append(Persona(input()))

for persona in personas:
    print(persona)
