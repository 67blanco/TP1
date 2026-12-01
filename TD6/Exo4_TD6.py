dico = {'cle1': 10, 'cle2': 20}
val = dico['cle2']
dico['cle1'] = 99
val = dico['cle3']
dico['cle3'] = 30

# Erreur
del dico['cle2']
val_sup = dico.pop('cle1')

dico = {'cle1' : 10, 'cle2' : 20, 'cle3' : 30, 'cle4' : 40, 'cle5' : 50}
#Clés
for cle in dico.keys():
    print(cle)

#Valeurs
for val in dico.values():
    print(val)

#Clés & valeurs
for cle, val in dico.items():
    print(f'La clé : {cle} a pour valeur : {val}')

#Enumeration...
for i, cle, val in enumerate (dico.keys()):
    print(f"La cle numero {i} : {cle} a pour valeur : {val}")