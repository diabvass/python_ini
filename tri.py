import statistics # pour les stats comme moyenne, modal, écart-type ...
import math # basique
import heapq # spécifique pour sorted coupé

notes = [12, 20,14, 2, 5, 17,72]
mots = ["banane", "kiwi", "mangue", "azi"]

minimum = min(notes)
maximunm = max(notes)
nombre = len(notes)
somme = sum(notes)
moyenne = statistics.mean(notes)
produit = math.prod(notes)


tabCroissant = sorted(notes)
tabDecroissant = sorted(notes, reverse = True)
troisCroissant = heapq.nlargest(3, notes)
troisDecroissant = heapq.nsmallest(3, notes)

motsCroissant = sorted(mots, key=len) #Trier avec une clé

# tri croissant manuel

#notes = []

#while True:
  #val = int(input('Entre un nombre du Tableau : '))
  #if val == 0 :
    #break
 # notes.append(val)
  
# for i in range(len(notes)):
   # pos_min = i # position min
  
    #for j in range(i+1, len(notes)):
       # if notes[j] < notes[pos_min]:
          #  pos_min = j

    # échange avec le minimum trouvé
   # notes[i], notes[pos_min] = notes[pos_min], notes[i]
    
#print('Tableau croissant trié :', notes)
