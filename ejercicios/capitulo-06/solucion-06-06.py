numero = int(input())

es_primo = numero >= 2
divisor = 2

while es_primo and divisor < numero:
    if numero % divisor == 0:
        es_primo = False
    divisor += 1

if es_primo:
    print("Es primo")
else:
    print("No es primo")
