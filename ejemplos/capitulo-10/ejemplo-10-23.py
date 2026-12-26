# Error intencionado: este programa debe fallar
notas = {"Luis": 3, "Ana": 9, "Eva": 4}

for nombre in notas:
    if notas[nombre] < 5:
        del notas[nombre]