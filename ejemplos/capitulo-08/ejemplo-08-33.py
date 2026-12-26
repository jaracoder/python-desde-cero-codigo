lunes = ["pan", "leche"]
martes = lunes
miercoles = lunes.copy()
print(lunes == miercoles)
print(lunes is miercoles)
print(lunes is martes)