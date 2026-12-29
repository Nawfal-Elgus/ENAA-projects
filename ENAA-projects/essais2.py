number = int(input("Entrez un nombre : ")) 
if number % 2 == 0:
    print(f"{number} est un nombre pair.") 
else:
    print(f"{number} est un nombre impair.")
#on essaie 0,7, et -4... ça marche
#on utilise essais maintenant avec 17, 18 et 19... on attend respectivement impair, pair et impair.
# deuxieme partie 
note = 16
if note >= 10:
    print("passable")
elif note >= 14:
    print("bien")
else:
    print("non admis")
# la note 16 retourne passable tandis qu'elle est bien 
# notre code 
if note < 0 or note > 20 : 
    print("erreur")
elif note < 10  :
    print("non admis")
elif note >= 14 :
    print("bien")
else :
    print("passable")



 
    




