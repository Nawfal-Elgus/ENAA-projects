volume_eau = float(input("entrer le volume d'eau : "))
if volume_eau < 0 :
    print("valeur invlalide")
elif volume_eau <= 6 :
    A_payer = volume_eau * 2
    print(f"vous devez payer {A_payer}")
elif volume_eau <= 20 :
    volume_eau= volume_eau - 6
    A_payer = 12 + volume_eau * 5
    print(f"vous devez payer {A_payer}")
else :
    volume_eau= volume_eau - 20
    A_payer = 82 + volume_eau * 8
    print(f"vous devez payer {A_payer}")

