list_num = [2, 7, 4, 2, 1, 6, 3, 7, 6, 10]
lista_ordenada = []

while list_num:
    minim = min(list_num)
    lista_ordenada.append(minim)
    list_num.remove(minim)
print("Llista ordenada:", lista_ordenada)


list_num2 = [2, 7, 4, 2, 1, 6, 3, 7, 6, 10]

for i in range(len(list_num2)):
    minim = i

    for j in range(i + 1, len(list_num2)):
        if list_num2[j] < list_num2[minim]:
            minim = j
    list_num2[i], list_num2[minim] = list_num2[minim], list_num2[i]

print("Llista ordenada:", list_num2)

list_num3 = [2, 7, 4, 2, 1, 6, 3, 7, 6, 10]
for i in range(len(list_num3)):
    numero = list_num3[i]
    j = i - 1

    while j >= 0 and list_num3[j] > numero:
        list_num3[j + 1] = list_num3[j]
        j -= 1

    list_num3[j + 1] = numero

print("Llista ordenada:", list_num3)