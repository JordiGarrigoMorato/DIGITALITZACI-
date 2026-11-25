list_num = [2, 7, 4, 5, 1, 8, 3, 9, 6, 10]

llista_invertida = []
for x in range(len(list_num)-1, -1, -1):
    llista_invertida.append(list_num[x])
print("Llista invertida:", llista_invertida)