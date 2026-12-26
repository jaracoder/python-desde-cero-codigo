import math

primero = int(input())
segundo = int(input())

mcd = math.gcd(primero, segundo)
mcm = primero * segundo // mcd

print(f"MCD: {mcd}")
print(f"MCM: {mcm}")
