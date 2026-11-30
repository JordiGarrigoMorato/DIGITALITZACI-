frase = input("Escriu una frase : ").lower()
contador = {}

for paraula in frase.split():
    contador[paraula] = contador.get(paraula, 0) + 1

print(contador)