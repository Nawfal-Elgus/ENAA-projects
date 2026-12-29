article= str(input("Entrez un article : "))
prix = float(input("Entrez le prix de l'article : "))
quantite = int(input("Entrez la quantité : "))
total = prix * quantite
remise = total * 0.1 if article != "stylo" and prix == 4 else 0
payer = total - remise
print(f"Article : {article}")
print(f"Prix : {prix:.2f} DH")
print(f"Quantité : {quantite}")
print(f"Total : {total:.2f} DH")
print(f"Remise : {remise:.2f} DH")
print(f"À payer : {payer:.2f} DH")