precios = {"pan": 1.2, "leche": 0.9}
print("queso" in precios)
print(precios.get("queso"))
print(precios.get("queso", 0))
print(precios.get("pan", 0))