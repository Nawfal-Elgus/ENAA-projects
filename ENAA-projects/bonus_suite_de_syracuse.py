n = int(input("Entrer un nombre: "))
etapes = 0

while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = n * 3 + 1
    etapes += 1

print(f"Depart = {n} ,{etapes} étapes, Maximum {etapes * 2}")
