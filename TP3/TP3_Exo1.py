tab = [1, "Eh !", 3, "Oh !"] #crée une liste contenant 4 éléments
print(type(tab)) #affiche <class 'list'>
for val in tab : #parcourt chaque élément de la liste et l'affiche
    print (val) #affiche la variable val

tab[3] = "Ah! "
for i in range(len(tab)) : #va de 1 à 3 grâce à la liste
    print(tab[i])
i=0

while i < len(tab) : #répète l'affichage tant que i est inférieur à 4.
    print(tab[i])
    i+=1 #augmente i de 1 à chaque tour pour éviter une boucle infinie












