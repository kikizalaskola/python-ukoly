
def prvni_vetsi_nez(cisla, prah):
    i =0
    while i  < len(cisla):
        
        if cisla[i] > prah:
            return cisla[i]
        i += 1


def prvni_vetsi_nez_2(cisla,prah):
    i = 0
    while i < len(cisla):
        
        if prah <  cisla[i]:
            return cisla[i]
        i += 1



cisla = [5, 1, 8, 0, 7, 9]
prah = 2
print(prvni_vetsi_nez(cisla, prah))
print(prvni_vetsi_nez_2(cisla, prah))
























