eleve = {
  "nom": "Fekir",
  "age": 17,
  "note": 15
}
nom = eleve["nom"]   # eleve['cle'] pour lire
# pour éviter une erreur si la clé n'existe pas
nom = eleve.get("nom", "introuvable") # get("clé", defaut)

# modifier et ajouter
eleve["note"] = 18        # note = 18
eleve["classe"] = "3ème"  # ajouter, si la clé n'existe pas, Python la crée

# parcourir clé
#for cle in eleve :
  #print(cle)
  
# parcourir par valeur
#for valeur in eleve.values() :
  #print(valeur)
  
# tout parcourir
for cle, valeur in eleve.items() :
  print(cle, ': ', valeur)