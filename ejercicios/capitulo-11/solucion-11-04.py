def interes_compuesto(capital, tasa=5.0, anios=1):
    return capital * (1 + tasa / 100) ** anios


capital = float(input())
tasa = input()
anios = input()

if tasa == "-" and anios == "-":
    final = interes_compuesto(capital)
elif anios == "-":
    final = interes_compuesto(capital, float(tasa))
elif tasa == "-":
    final = interes_compuesto(capital, anios=int(anios))
else:
    final = interes_compuesto(capital, float(tasa), int(anios))
print(f"Capital final: {final:.2f}")
