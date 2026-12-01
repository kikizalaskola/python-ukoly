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
    
def troj_prav_levy(zakladna):
    zakladna = int(input("Jaká bude jeho základna?"))
    i = 1
    while i <= zakladna:
        
        print("*" *(i))
        i +=1

def troj_prav_pravy(zakladna):
    zakladna = int(input("Jaká bude jeho základna?"))
    mezery = 1
    i = 1
    while i <= zakladna:
        mezery = zakladna - i
        print(" "* mezery,"*" * i)
        i +=1

def troj_r_lich(zakladna):
    zakladna = int(input("Jaká bude jeho základna?"))
    mezery = 1
    i = 1
    while i <= zakladna:
        mezery = int((zakladna - i)/2)
        if i%2 == 1:
            print(" "* mezery,"*" * i, " "* mezery)
        i +=1

def troj_r_sud(zakladna):
    zakladna = int(input("Jaká bude jeho základna?"))
    mezery = 1
    i = 2
    while i <= zakladna:
        mezery = int((zakladna - i)/2)
        if i%2 == 0:
            print(" "* mezery,"*" * i, " "* mezery)
        i +=1

#Začatek výstupu
print("VÍTEJ V PROGRAMU PRO KRESLENÍ GEOMETRICKÝCH TVARŮ")
print("Zádavejte platné výrazy: [c, o, op, tpl, tpp, tr, trl, trs]")

pokracovat = True
while pokracovat:

    typ_obrazku = str(input("Jakej chcete vykreslit obraz? "))

    if typ_obrazku == "c":
        ctverec(0)

    if typ_obrazku == "o":
        obdelnik(0, 0)
    if typ_obrazku == "op":
        obdelnik_prazdny(0, 0)
    if typ_obrazku == "tpl":
        troj_prav_levy(0)
    if typ_obrazku == "tpp":
        troj_prav_pravy(0)
    if typ_obrazku == "trl":
        troj_r_lich(0)
    if typ_obrazku == "trs":
        troj_r_sud(0)
    

    #Chce uživatel pokračovat
    odpoved = str(input("Chceš vysvětlit další obrazec? [ano/ne] " )).lower()
    if odpoved != "ano":
        pokracovat = False
