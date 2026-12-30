# si on enleve la ligne n=n+1 dans while la boucle ne s'arrete pas
for i in range (1,10):
    if i == 4:
        continue
    elif i == 8 :
        print(f"{i}")
        break
    else:
        print(f"{i}")
while True:
    mot=input("entrer un mot: ")
    if mot == "stop" :
        break
    else:
        continue
