for fila in range(1, 4):
    for asiento in range(1, 6):
        if asiento == 3:
            break
        print(f"{fila}-{asiento}", end=" ")
    print()