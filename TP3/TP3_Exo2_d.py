X, N, S : entier

Début
    Ecrire("Donner une valeur pour X : ")
    Lire(X)

    N <- 0
    S <- 0

    Tant que S + N + 1 <= X faire
        N <- N + 1
        S <- S + N
    Fin Tant que

    afficher("Le plus grand nombre N est : ", N)
Fin