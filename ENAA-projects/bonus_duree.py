duree = int(input("entrer la duree en seconde"))
heures = duree // 3600
min = (duree % 3600) // 60
seconde = duree - heures * 3600 - min * 60
print(f"ur taxi journey should take {heures}hours {min} minutes and {seconde} secs ")