simbolo = input()
area = int(input())
base = int(input())

altura = area // base

for _ in range(altura):
    print(simbolo * base)
