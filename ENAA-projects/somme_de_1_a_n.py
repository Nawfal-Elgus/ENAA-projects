N = int(input("Entrer N: "))
n = 0
for i in range(1, N + 1):
    n = n + i

if n == N * (N + 1) // 2:
    print(f"Votre somme est: {n}")
else:
    print("Erreur de calcul")


    