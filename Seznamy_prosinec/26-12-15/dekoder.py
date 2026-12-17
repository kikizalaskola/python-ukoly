#Kodér z abecedy do morseovky


#funkce překládá pouze jeden znak
def preloz_znak(a, m, z):     #a=abeceda, m=morseovka, z=znak
    i=0
    while i < len(a):
        if z == a[i]:       #porovnává znak se seznamem abecedy, potom dle indexu returne hodnotu v morseovce
            return m[i]
        i += 1 

#funkce přeloží celou větu s pomocí funkce preloz_znak()
def preloz_vetu (a, m, veta):
    i = 0
    novy_seznam = ""
    while i < len(veta):
        if veta[i] != " ":      #když mezera není přeloží znak, když ne napíše pouze "/"
            novy_seznam += preloz_znak(a,m, veta[i])
            novy_seznam += "/"
        else:
            novy_seznam += "/"
        i+= 1
    return novy_seznam

#funkce předělá větu s diakritikou na bez diakritiky 
def odstran_diakritiku(d, bd, text):   #d= seznam s diakritikou, bd= seznam bez diakritiky
    i = 0
    znak = ""
    vysledek = ""
    while i < len(text):
        znak = text[i]
        vysledek += je_diakritika(d, bd, znak)
        i += 1
    return vysledek
# jestli znak je v diakritice přepíše/returne bez ní
def je_diakritika(d, bd, znak):
        l = 0
        while l < len(d):
            if znak == d[l]:
                znak = bd[l]
                return znak
            l += 1
        return znak     
            
#Seznamy s abecedou a morseovkou

abeceda = [
        "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
        "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"
    ]
morseovka = [
        ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---", "-.-", ".-..", "--",
        "-.", "---", ".--.", "--.-", ".-.", "...", "-", "..-", "...-", ".--", "-..-", "-.--", "--.."
    ]
#seznamy s písmenami, které diakritiky mají a seznam bez diakritiky 
s_diakritikou = [ "Á", "Č", "Ď", "É", "Ě", "Í", "Ň", "Ó", "Ř", "Š", "Ť", "Ú", "Ů", "Ý", "Ž" ] 
bez_diakritiky = [ "A", "C", "D", "E", "E", "I", "N", "O", "R", "S", "T", "U", "U", "Y", "Z" ]



# Hlavní kód
text = str(input("Zadejte větu: "))
text = text.upper()
veta = odstran_diakritiku(s_diakritikou, bez_diakritiky, text)
print (f"Vaše věta v morseovce zní: {preloz_vetu(abeceda,morseovka,veta)}")

