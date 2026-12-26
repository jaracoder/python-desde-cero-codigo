def todas_aprobadas(notas):
    for nota in notas:
        if nota >= 5:
            return True
    return False


print(todas_aprobadas([7, 3]))