def sumar_digitos(numero):
    total = 0
    for digito in numero:
        total += int(digito)
    return total


def main():
    numero = input()
    print(f"La suma de los dígitos es: {sumar_digitos(numero)}")


main()
