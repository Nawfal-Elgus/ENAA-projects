n = int(input("entrer un nombre: "))
N=0
essais = 0
while N != n:
    N=int(input("deviner le nombre: "))
    essais +=1
    if N < n :
        print("plus grands")
    elif N < n :
        print("plus petit")
    else:
        print(f"bravo..Touver en {essais} essais")