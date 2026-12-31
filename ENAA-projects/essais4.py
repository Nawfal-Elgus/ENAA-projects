# car la fonction double_affiche() ne retourne rien .... donc est none tout simplement
def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 8
assert double(-1) == -2
print("tout va bien")
# quand on Change "double(-1) == 61" et on lance le programme ça retourne "AssertionError"
note = float(input("entrer votre note: "))
def mention_note(note):
    if note < 0 or note > 20 :
      print("Note invalide")
    elif note < 10 :
      print("non admis")
    elif note >= 10 and note < 12 :
      print("passable")
    elif note < 14 and note >= 12 :
      print("Assez bien")
    elif note < 16 and note >= 14 :
      print("Bien")
    else :
      print("très Bien")
mention_note(note) #on fait appelle à la fonction...
