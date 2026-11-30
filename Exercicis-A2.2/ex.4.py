
#a
input("Escull un pais: ")
capital_pais = {"Espanya": "Madrid", "França": "París", "Itàlia": "Roma"}
pais= "Itàlia" , "Espanya" , "França"

if pais in capital_pais.keys():
    print("la capital de ",pais," és ",capital_pais[pais],"." )
else:
    print("No tinc aquest pais")


#b

capital=capital_pais.get(pais,"No tinc aquest pais")
if capital != "No tinc aquest pais" :
    print("la capital de ",pais, " és ",capital_pais)