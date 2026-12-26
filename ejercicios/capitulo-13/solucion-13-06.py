def clasificar_edad(edad):
    if edad < 0 or edad > 120:
        return "Inválida"
    if edad <= 12:
        return "Niño"
    if edad <= 17:
        return "Adolescente"
    if edad <= 64:
        return "Adulto"
    return "Mayor"


cantidad = int(input())

for _ in range(cantidad):
    edad = int(input())
    print(f"{edad}: {clasificar_edad(edad)}")
