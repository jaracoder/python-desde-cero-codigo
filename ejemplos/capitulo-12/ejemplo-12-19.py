from collections import Counter

votos = ["playa", "monte", "playa", "lago"]
conteo = Counter(votos)
print(conteo["playa"])
print(conteo["desierto"])