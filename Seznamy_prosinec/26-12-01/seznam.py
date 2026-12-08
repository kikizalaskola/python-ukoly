#příkldy na seznamy - teploty
teploty = [2, 5.3, 7.5, 6.4, 10.2, 9.4, -5.3]
print(teploty)
print(teploty[0])       #nule je první index (vcypíše první prvek v seznamu)
print(teploty[3])
print(teploty[-2])

#algoritmus průměrná teploty
i = 0
soucet = 0
while i < len(teploty):
    soucet += teploty[i]
    i+=1                        #porDOVE CISLO PRVKU
print(soucet/ len(teploty))
#Vypsání posledního prvku
print(F"Teplota poslední den je: {teploty[len(teploty)-1]}")

#vypsání seznamu pozpátku
i= len(teploty)
while i>0:
    i-=1
    print(teploty[i])

#Základní operace se seznamy

#Přidá prvek na konec seznamu
teploty.append(5)
print(teploty)

teploty.pop()
print(6.4 in teploty)