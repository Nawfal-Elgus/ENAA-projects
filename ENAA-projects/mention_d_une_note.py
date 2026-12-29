note = float(input("entrer votre note: "))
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
