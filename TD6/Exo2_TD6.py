mon_equipement = "SW_01"
debit = 987.654321
nb_paquets = 123456789
taux_perte = 0.3456

print("Equoement : %s" %nom_equipement)
print("Debit : %s 2f Mbits" %debit)
print("Nombre de Paquets : %d" %nb_paquets)

print("\nEquiement : {}".formation(nom_equipement))
print("Debit : {:.2f} Mbits".format(debit))
print("Nombre de Paquets : {}".formation(nb_paquets))

print(f"\nEquiemenet : {nom_equipement}")
print(f"Debit : {debit:.2f} Mbits")
print(f"Taux de perte : {taux_perte:.2%}")
print(f"Nombre de Paquets : {nb_paquets}")
print(f"Nimbre de Paquets : {nb_paquets:,}")
print(f"Nimbre de Paquets : {nb_paquets:_}")
print(f"Nimbre de Paquets : *{nb_paquets:>12}*")
print(f"Nimbre de Paquets : *{nb_paquets:^12}*")
print(f"Nimbre de Paquets : *{nb_paquets:<12}*")