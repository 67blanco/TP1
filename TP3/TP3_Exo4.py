import random

nbr_secret = random.randint(1,100)
proposition = -1
essai = 0
while proposition != nbr_secret:
    proposition = int(input("entrez un numero entre 1 et 100 : "))
    essai = essai + 1
    if proposition > nbr_secret :
        print("Le nombre secret est inferieur")
    elif proposition < nbr_secret :
        print("Le nombre secret est superieur")
    else :
        print("Bravo, vous avez reussi le nombre secret est", nbr_secret)
print("Le nombre d'essai est", essai)