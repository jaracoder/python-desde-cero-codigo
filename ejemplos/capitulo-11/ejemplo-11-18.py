def media(numeros):
    if len(numeros) == 0:
        return 0
    return sum(numeros) / len(numeros)


print(media([7, 8, 6]))
print(media([10, 5]))
print(media([]))