cisla = [3,-1,2,9,-3,-5,4,0]

def vycistit(seznam):
    i =0
    while i < len(seznam):
        cislo = seznam[i]
        if cislo < 0:
            seznam.pop(i)
        else:
            i +=1

def fifo(seznam):
    pocitadlo = 1
    pocet_prvku = len(seznam)
    while pocitadlo <= pocet_prvku:
        cist= seznam.pop(0)
        if cist >= 0:
            seznam.append(cist)
        pocitadlo +=1

print(cisla)
vycistit(cisla)
print(cisla)



