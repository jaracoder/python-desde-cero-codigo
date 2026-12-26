class Persona:
    def __init__(self, nombre, edad, direccion):
        self.nombre = nombre
        self.edad = edad
        self.direccion = direccion

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")
        print(f"Dirección: {self.direccion}")

    def modificar_direccion(self, nueva_direccion):
        self.direccion = nueva_direccion
        print(f"La dirección se ha modificado a: {nueva_direccion}")


persona1 = Persona(input(), int(input()), input())
persona2 = Persona(input(), int(input()), input())
nueva_direccion = input()

print("Información de Persona 1:")
persona1.mostrar_informacion()
print()
print("Información de Persona 2:")
persona2.mostrar_informacion()
print()

persona1.modificar_direccion(nueva_direccion)
persona1.mostrar_informacion()
