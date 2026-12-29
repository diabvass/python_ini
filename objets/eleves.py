eleves = [
    {"nom": "Fekir", "age": 17, "note": 12},
    {"nom": "Awa", "age": 16, "note": 18},
    {"nom": "Kofi", "age": 17, "note": 9},
]

# La moyenne de la classe
moyenne = sum(e["note"] for e in eleves) / len(eleves)

# élèves admis
admis = [ e for e in eleves if e["note"] >= 10]

# la meilleure note
meilleure_note = max(e['note'] for e in eleves)

# Le meilleur élève : {'nom': '...', ...}
premier = max(eleves, key=lambda e: e['note'])

# Les 2 meilleurs élèves : [{'nom': '...', ...}, {'nom': '...', ...}]
top2 = sorted(eleves, key=lambda e: e['note'], reverse=True)[:2]

# parcourir tous
for eleve in eleves :
  for cle, valeur in eleve.items() :
    print(cle, ": ", valeur)
  print("-------")

# plus simple
for eleve in eleves :
  print(eleve['nom'],", note :", eleve['note'] )

# les admins
print("La liste des admins")
for ad in admis :
  print(ad['nom'], ad['age'] , 'ans' )

print('la moyenne de la classe :',moyenne)