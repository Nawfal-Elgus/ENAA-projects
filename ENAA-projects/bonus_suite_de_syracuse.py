i=0
etapes= 0
n = int(input("entrer un nombre: "))
while i != 1 :
    if n % 2 == 0:
        i=n/2
        n=i
        etapes +=1
    elif n % 2 != 0:
        i=n*3 + 1
        n=i
        etapes +=1
    else:
        print(f"{etapes} etapes")
