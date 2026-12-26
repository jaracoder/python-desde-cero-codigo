with open("notas.txt", "r", encoding="utf-8") as archivo:
    for linea in archivo:
        if linea == "Comprar pan":
            print("Encontrada")

print("Fin")