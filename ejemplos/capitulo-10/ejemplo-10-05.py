precios = {"pan": 1.2, "leche": 0.9, "sal": 0.6}
del precios["sal"]
antiguo = precios.pop("pan")
print(antiguo)
print(precios)