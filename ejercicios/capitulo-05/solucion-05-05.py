lado_a = float(input())
lado_b = float(input())
lado_c = float(input())

if (lado_a + lado_b <= lado_c or lado_a + lado_c <= lado_b
        or lado_b + lado_c <= lado_a):
    print("No es un triángulo")
elif lado_a == lado_b == lado_c:
    print("Equilátero")
elif lado_a == lado_b or lado_a == lado_c or lado_b == lado_c:
    print("Isósceles")
else:
    print("Escaleno")
