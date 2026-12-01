liste = ['a', 450, 3.54, True, "Hello", 450]

#         0    1    2    3        4
#        -5   -4   -3   -2       -1

print(liste)
print(liste[2])
print(liste[-2])

liste[3] = False
indice = liste.index('450')
print(f"Indice de 450 : {indice}")
# indice = liste.index('200') #Si on demande l'index qui n'existe pas = ERREUR
# print(indice)

print(f"longeur : {len(liste)}")

liste = [1, 4, 6, 3, 1, 9, 4, 3, 1]
print(liste)
print(f"nb de 1 : {liste.count(1)}")
print(f"nb de 4 : {liste.count(4)}")
print(f"nb de 2 : {liste.count(2)}")
#Dans ce cas quand il demande de générer un élément qui n'existe pas il ne génère pas d'erreur

liste = [10, 20, 30]
liste.append(40) #liste.append sert à ajouter un élément à la fin d'une liste
print(liste)
liste.extend([50, 60]) #liste.extend ajoute directement une liste dans la liste de base
print(liste)
liste.insert(2, 25)
print(liste)

liste = [10 , 20, 30, 40 , 50, 60]
print(liste)
liste.remove(40)
print(liste)
element_supprime = liste.pop(1) #liste.pop sert à récupérer l'élément que l'on supprime
print(liste)

liste.clear() #Vide une liste
print(liste) #Donc lors du "print" il n'y a rien car la liste est vide

liste = [10, 20, 30, 40, 50, 60]
if 10 in liste:
    print("Oui")

if 15 not in liste:
    print("Non")
