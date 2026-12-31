def prix_course(compteur,heure):
    if heure < 0 or heure > 24 : 
      print("erreur , heure non valide")
    elif heure >= 20 or heure < 6 :
      A_payer = 1.5 * compteur
      print(f"vous devez payer {A_payer}")
    else :
      A_payer = compteur
      print(f"vous devez payer {A_payer}")
    return A_payer
assert prix_course(10, 19) == 10
assert prix_course(10, 20) == 15
assert prix_course(10, 5) == 15
print("tout va bien")