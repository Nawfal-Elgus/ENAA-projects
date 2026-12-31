Prix_au_compteur = float(input("entrer la valeur du compteur: "))
heure = int(input("entrer l'heure: "))
if heure < 0 or heure > 24 : 
    print("erreur , heure non valide")
elif heure >= 20 or heure < 6 :
    A_payer = 1.5 * Prix_au_compteur
    print(f"vous devez payer {A_payer}")
else :
    A_payer = Prix_au_compteur
    print(f"vous devez payer {A_payer}")