#Funkce otoci seznam

def otoc_seznam(seznam):
    i = 0
    delka = len(seznam)
    otoceny_seznam = []

    while i < delka:
        cislo = seznam.pop()
        otoceny_seznam.append(cislo)
        i += 1
    return otoceny_seznam

def otoc_seznam_2(seznam):
    i = len((seznam)) - 1

    cislo = []
    while i >= 0:
        cislo.append(seznam[i])
        i -= 1
    return cislo
    

s = [2, 1, 9, 7, 4, 3]
p = [2, 1, 9, 7, 4, 3]
print(otoc_seznam(s))


print(otoc_seznam_2(p))






