def factorielle(n):
    s=1
    for i in range(1,n+1):
        s= s * i
    return s
def est_carre_parfait(nombre):
    if nombre < 0:
        return False
    for i in range(1, nombre + 1):
        if nombre == i * i:
            return True
        if i * i > nombre:      # on a dépassé la racine → inutile de continuer
            return False
    return False 
print(factorielle(5))
print(est_carre_parfait(49))