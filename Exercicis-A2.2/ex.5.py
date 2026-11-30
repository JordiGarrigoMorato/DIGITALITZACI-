palabra= input("Escull una paraula : ").lower()
contador = {}

for lletra in palabra:
    contador[lletra]= contador.get(lletra, 0) +1

print (contador)