#Program vykresluje geometrické tvary


#funkce pro vykreslení funkce
def ctverec(strana):
    strana = int(input("Jak velká má být jeho strana? "))
    radek=0
    while radek < strana:
        print(strana*"*")
        radek +=1

def obdelnik (A, B):
    A = int(input("Zadejte stranu A: "))
    B = int(input("Zadejte stranu B: "))
    for i in range(B):
        print(A * "*")

    # radek = 0
    # while radek < strana:
    #        print(strana*"*")
    #        radek +=1

def obdelnik_prazdny (A, B):
    A = int(input("Zadejte stranu A: "))
    B = int(input("Zadejte stranu B: "))
    mezery = A-2
    for i in range(B):
        if i <1 or i == B-1:
            print(A * "*")
        else:
            print("*", mezery * " ", "*")
    
      



#Začatek výstupu
print("VÍTEJ V PROGRAMU PRO KRESLENÍ GEOMETRICKÝCH TVARŮ")


pokracovat = True
while pokracovat:

    typ_obrazku = str(input("Jakej chcete vykreslit obraz? "))

    if typ_obrazku == "c":
        ctverec()

    if typ_obrazku == "o":
        obdelnik(0,0)
    if typ_obrazku == "op":
        obdelnik_prazdny(0,0)

    #Chce uživatel pokračovat
    odpoved = str(input("Chceš vysvětlit další obrazec? [anoúne] " )).lower()
    if odpoved != "ano":
        pokracovat = False
