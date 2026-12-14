#Kazdy prvni vynasobi
def vynasob_dvema(seznam):
    i = 0
    cislo = 0
    while i < len(seznam):
        cislo = seznam.pop(0)
        cislo *= 2
        seznam.append(cislo)
        i +=1
    return seznam
#Hlavni kod
seznam = [5,1,2,3,7]
print(seznam)
print(vynasob_dvema(seznam))