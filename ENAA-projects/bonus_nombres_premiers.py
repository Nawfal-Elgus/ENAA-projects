
def est_premier(n):
    if n < 2:
        return False
    s = 0
    for i in range(1, n + 1):
        if n % i == 0:
            s += 1
        if s > 2:              
            return False
    return s == 2              
print(est_premier(7))
def compter_premiers(limite):
    z=0
    for i in range(limite):
     if est_premier(i)== True:
         z +=1
    else:
        return z
print(compter_premiers(20))
