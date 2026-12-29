A = float(input("entrer valeur de A: "))
B = float(input("entrer valeur de B: "))
C = float(input("entrer valeur de C: "))
if A == 0 or B == 0 or C == 0 :
    print("le produit est nul")
else:
    if A < 0 and B > 0 and C > 0:
       print("le produit est negatif")
    elif B < 0 and A > 0 and C > 0:
       print("le produit est negatif")
    elif A > 0 and B > 0 and C < 0 :
       print("le produit est negatif")
    else :
       print("le produit est positif")
 