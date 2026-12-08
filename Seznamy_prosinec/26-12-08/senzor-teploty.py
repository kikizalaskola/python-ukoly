def den(i):
    if i == 0:
        return "Pondělí"
    if i == 1:
        return "Úterý"
    if i == 2:
        return "Středu"
    if i == 3:
        return "Čvrtek"
    if i == 4:
        return "Pátek"
    if i == 5:
        return "Sobotu"
    if i == 6:
        return "Neděli"

def prumer(seznam):
    i = 0
    soucet = 0
    while i < len(seznam):
        soucet += seznam[i]
        i+=1                        #porDOVE CISLO PRVKU
    prumer = soucet/ len(seznam)
    return prumer

def min(seznam):
    minimum = seznam[0] #predpokladam ze je nejmensi
    i = 0
    while i < len(seznam): # pokud neni zmenim
        if seznam[i]< minimum:
            minimum = seznam[i]
        i += 1
    return minimum
    
#Zapisovani hodnot
def zapis():
    teploty =[]
    i=0
    while i <7:
        teploty.append(int(input(f"Zadejte teplotu v {den(i)}: ")))
        i +=1
    return teploty


teploty = zapis()
print(teploty)
print(prumer(teploty))
print(min(teploty))