n = int(input())

suma = 0
for digito in str(n):
    suma += int(digito)
    print(f"Dígito {digito}: suma = {suma}")

print(f"Suma total: {suma}")
