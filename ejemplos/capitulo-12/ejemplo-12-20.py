from collections import Counter

votos = ["playa", "monte", "playa", "lago"]
conteo = Counter(votos)

for lugar, cantidad in conteo.most_common(2):
    print(f"{lugar}: {cantidad}")