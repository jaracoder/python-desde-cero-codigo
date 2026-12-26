socio = False
estudiante = True
domingo = False

print(socio or estudiante and domingo)
print((socio or estudiante) and domingo)
socio = True
print(socio or estudiante and domingo)
print((socio or estudiante) and domingo)