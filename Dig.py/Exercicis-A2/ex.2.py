list_num = [2, 7, 4, 5, 1, 8, 3, 9, 6, 10]

X = int(input("Introdueix un número de la llista : "))

contador = 0
for numero in list_num:
    if numero == X:
        contador += 1
print("El número", X, "apareix", contador, "vegades a la llista.")