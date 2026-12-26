def descomponer(segundos):
    horas, resto = divmod(segundos, 3600)
    minutos, resto = divmod(resto, 60)
    return horas, minutos, resto


cantidad = int(input())

for _ in range(cantidad):
    horas, minutos, segundos = descomponer(int(input()))
    print(f"{horas:02d}:{minutos:02d}:{segundos:02d}")
