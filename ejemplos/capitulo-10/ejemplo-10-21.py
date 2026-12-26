precios = {"pan": 1.2}
rebajas = precios
rebajas["pan"] = 1
print(precios)

rebajas = precios.copy()
rebajas["pan"] = 0.8
print(precios)