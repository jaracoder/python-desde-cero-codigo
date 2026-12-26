def todas_aprobadas(notas):
    for nota in notas:
        if nota < 5:
            return False
    return True


print(todas_aprobadas([7, 5, 9]))
print(todas_aprobadas([7, 3, 9]))