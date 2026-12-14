
def prvni_vetsi_nez(cisla, prah):
    i =-1
    while i  < len(cisla):
        i += 1
        if cisla[i] > prah:
            return cisla[i]



def prvni_vetsi_nez_2(cisla,prah):
    i = -1
    while i < len(cisla):
        i += 1
        if prah <  cisla[i]:
            return cisla[i]




cisla = [5, 1, 8, 0, 7, 9]
prah = 2
print(prvni_vetsi_nez(cisla, prah))
print(prvni_vetsi_nez_2(cisla, prah))
























