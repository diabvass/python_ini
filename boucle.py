notes = [12, 4, 2, 89, 7, 4]
double = [n * 2 for n in notes]  # x2
passable = [n for n in notes if n >= 10]
sliceJs = notes[0:3]

print('notes : ', notes)      # [12, 4, 2, 89, 7, 4]
print('double : ', double)    # [24, 8, 4, 178, 14, 8]
print('passable : ', passable) # [12, 89]
print('slice 0,3 : ',sliceJs)        # [12, 4, 2]


for i in range(5):
  print('for : ',i)
j = 0
while j < 5 :
  print('while : ', j)
  j += 1

  # ce que j'ai compris
  '''
  il y a deux principales boucles en python : for et while.
  on n'a besoin d'initialiser for mais while, obligatoire.
  équivalent de filter et map respectivement à la ligne 3 et 2
  '''