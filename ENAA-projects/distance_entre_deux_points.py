import math
x1, y1, x2, y2 = map(float, input("Entrez les coordonnées des deux points (x1 y1 x2 y2) : ").split())
#une methode plus effice pour avoir les quatre coordonnées
distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print(f" Distance: {distance:.2f}")