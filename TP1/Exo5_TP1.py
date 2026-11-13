
jour = int(input("Jour entre 1 et 31 : "))
heure = int(input("Heure entre 0 et 23: "))
minute = int(input("Minute entre 0 et 59: "))

minutes_ecoulees = jour * 1440 + heure * 60 + minute
print(f"Le nombre de minutes éoulées depuis le début du mois est :", minutes_ecoulees )

