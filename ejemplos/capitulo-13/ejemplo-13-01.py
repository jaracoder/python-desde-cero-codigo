# Error intencionado: este programa debe fallar
def media(notas):
    return sum(notas) / len(notas)


print(media([7, 8]))
print(media([]))