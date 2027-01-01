temp = int(input('Entrer la temperature : '))
print(temp)
def termo(t) :
  if not t :
    return 'Entrer une temperature d\'abord'
  if t <= 0 :
    return "État de glace"
  elif t > 100 :
    return 'État gazeux'
  else :
    return 'État liquide'

statu = termo(temp)

print(statu)