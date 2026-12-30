n = int(input("entrer la hauteur: "))
for i in range(n):
    print(" "*(n-i) + "*" *(i*2+1))