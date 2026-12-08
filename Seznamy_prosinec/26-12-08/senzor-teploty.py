#Tento program vyzívá uživatele k zadaní teplot do dnů v tejdnu a potom se vytvorenym seznamem dela ruzne operace
#definice dnu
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
    
#Výpočet prumeru
def prumer(seznam):
    i = 0
    soucet = 0
    while i < len(seznam):
        soucet += seznam[i]
        i+=1                        #poraDOVE CISLO PRVKU
    prumer = soucet/ len(seznam)
    return prumer

#Minimum
def min(seznam):
    minimum = seznam[0] #predpokladam ze je nejmensi
    i = 0
    while i < len(seznam): # pokud neni zmenim
        if seznam[i]< minimum:
            minimum = seznam[i]
        i += 1
    return minimum

#Vypocte podprumer teplot
def podprumer(seznam):
    i = 0
    pocet = 0   #kolik dnu je podprumernych
    prumer_seznamu = prumer(seznam)
    podprumer_seznam =[]
    while i < len(seznam):
        if seznam[i] < prumer_seznamu:
            pocet +=1
            podprumer_seznam.append(f"{den(i)} = {seznam[i]} °C")
        i +=1

    return podprumer_seznam

#Vypocte nadprumer teplot
def nadprumer(seznam):
    i = 0
    pocet = 0   #kolik dnu je podprumernych
    prumer_seznamu = prumer(seznam)
    nadprumer_seznam =[]
    while i < len(seznam):
        if seznam[i] > prumer_seznamu:
            pocet +=1
            nadprumer_seznam.append(f"{den(i)} = {seznam[i]} °C")
        i +=1

    return nadprumer_seznam

#Zapisovani hodnot teplot
def zapis():
    teploty =[]
    i=0
    while i <7:
        teploty.append(int(input(f"Zadejte teplotu v {den(i)}: ")))
        i +=1
    return teploty

# Hlavní kod programu
teploty = zapis()
print(teploty)
print(f"Průměr teplot je {prumer(teploty)} °C")
print(f"Minimum je {min(teploty)} °C")
print(f"Podprůměrné teploty jsou v {podprumer(teploty)}")
print(f"Nadprůměrné teploty jsou v {nadprumer(teploty)}")
