list_num = [2, 7, 4, 2, 1, 6, 3, 7, 6, 10]

lista_nova = []

for x in list_num:
    esta = False
    for y in lista_nova:
        if x == y:
            esta = True
            break
    if not esta:
        lista_nova.append(x)

print("La nova llista és:", lista_nova)
