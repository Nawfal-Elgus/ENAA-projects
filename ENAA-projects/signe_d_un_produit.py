A = float(input("entrer la valeur A: "))
B = float(input("entrer la valeur B: "))
if A == 0 or B == 0 :
    print("le produit est nul")
elif A < 0 and B > 0 :
    print("le produit est negatif")
elif B < 0 and A > 0 :
    print("le produit est negatif")
else :
    print("le produit est positif")