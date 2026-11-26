#Převodník IT číselných soustav a převodní tabulka

#
def cifra_na_znak(hodnota):
    if hodnota >= 0 and hodnota <=9:
        return(str(hodnota))
    if hodnota >=10:
        if hodnota == 10:
            hodnota = "A"
        if hodnota == 11:
            hodnota = "B"
        if hodnota == 12:
            hodnota = "C"
        if hodnota == 13:
            hodnota = "D"
        if hodnota == 14:
            hodnota = "E"
        if hodnota == 15:
            hodnota = "F"
        return(str(hodnota))


#Funkce na převod do jiné soustavy
def preved_soustavu(cislo, zaklad):
    vysledek=""
    hodnota =""
    if cislo <0:
        return None
    if zaklad !=2 and zaklad !=8 and zaklad !=16:
        return None

    while cislo !=0:
        zb = cislo %zaklad
        cislo = cislo//zaklad 
        vysledek = cifra_na_znak(zb) + vysledek

    return(vysledek)
#Cyklus pro v\stavení tabulky
cislo = 1
print("DEC \t BIN \t OCT \t HEX")
while cislo <=20:
    print(cislo, "\t",  preved_soustavu(cislo, 2), "\t", preved_soustavu(cislo, 8), "\t", preved_soustavu(cislo, 16)  )
    cislo +=1





