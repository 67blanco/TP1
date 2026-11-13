inf10 = 0
sup15 = 0
entre = 0
for i in range(10) :
    val = int(input("Entrez une valeur :"))
    while val < 0 or val > 20 :
        val = int(input("Entrez une valeur :"))
    if val < 10:
       inf10 = inf10 + 1
    elif val < 15 :
        sup15 = sup15 + 1
    else :
        entre = entre + 1
print("Le nombre de valeur inferieur a 10 est :",inf10)
print("Le nombre de valeur superieur a 10 est :",sup15)
print("Le nombre de valeur entre 10 et 15 est :",entre)