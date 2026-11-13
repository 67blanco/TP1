user =int(input("Entrez la valeur de la factorielle :"))

print("quel aglo tu veux utiliser ?")
print("A = aglo boucle for")
print("B = aglo boucle while")
choix = input("choix :")
f=1
i=1

if choix == "A":
    for i in range (1, user+1):
        f=f*i
        print("Intération", i, ":factorielle=",f)
    print("La factorielle est:", f)

if choix == "B":
    while i <= user :
        f=f*i
        print("Intération", i, ":factorielle=", f)
    print("La factorielle est:", f)