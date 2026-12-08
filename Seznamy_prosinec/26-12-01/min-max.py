#funkce seradi vzestupne a vipise prvni a posledmo imdex
def vypis():
    teploty.sort()
    print(f"Min: {teploty[0]}")
    print(f"Max: {teploty[len(teploty)-1]}")
#funkce porovnává postupne cila nez najde nejvetsi
def max(seznam):
    maximum = seznam[0]
    i = 0
    while i <len(seznam):
        if seznam[i]> maximum:
            maximum = seznam[i]
        i += 1
    return maximum
#funkce porovnává postupne cila nez najde nejmensi
def min(seznam):
    minimum = seznam[0]
    i = 0
    while i <len(seznam):
        if seznam[i]< minimum:
            minimum = seznam[i]
        i += 1
    return minimum

teploty = [2, 5.3, 7.5, 6.4, 10.2, 9.4, -5.3]

print(max(teploty))
print(min(teploty))
print(teploty)
vypis()
print(teploty)