list_num = [2, 7, 4, 2, 1, 6, 3, 7, 6, 10]
num = int(input("Introdueix un número per comprovar si està a la llista: "))
if num in list_num:
    print(f"El número {num} està a la llista.")
else:
    print(f"El número {num} no està a la llista.")