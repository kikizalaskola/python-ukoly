#porovnej_zaporna_cisla(seznam_a, seznam_b) 
# V cyklu while projde oba seznamy a spočítá záporná čísla v prvním i druhém seznamu. 
# Pomocí if na konci vrátí "první", "druhý" nebo "stejně" podle toho, který seznam má víc záporných čísel.
def porovnej(s1, s2):
    i = 0
    pocet1 = 0
    pocet2 = 0
    while i < len(s1):
        if s1[i] <0:
            pocet1 += 1
        i += 1
    i = 0
    while i < len(s2):
            if s2[i] <0:
                pocet2 += 1
            i += 1

    if pocet1 > pocet2:
         return "První"
    elif pocet1 < pocet2:
         return "Druhý"
    else:
         return "Stejný"

seznam1= [1, -5, 3, -7, -9, 2]
seznam2 = [-5, 2, -7, -3, -4]
print(porovnej(seznam1, seznam2))