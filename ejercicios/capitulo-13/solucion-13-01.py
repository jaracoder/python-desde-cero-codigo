dividendo = int(input())
divisor = int(input())

try:
    print(dividendo / divisor)
except ZeroDivisionError:
    print("No se puede dividir entre cero.")
