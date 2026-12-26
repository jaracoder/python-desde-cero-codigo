class Animal:
    pass


class Perro(Animal):
    pass


rex = Perro()
print(isinstance(rex, Perro), isinstance(rex, Animal))
print(isinstance("Rex", Perro), isinstance("Rex", str))