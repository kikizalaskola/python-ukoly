import urllib.request

url = "https://voskh.cz/envirotyden/index.php?lokalita=kutnahora"

#otevreni komunikace s webovym serverem, stazeni odpovědi ze serveru
odpoved = urllib.request.urlopen(url)

radek = odpoved.readline()      #ctu prvni radek (v Bytech)

srazky_celkem = 0
pocet_dnu = 0
while bool(radek):
    text_radku = radek.decode("utf-8")
    srazky = float(text_radku)
    if srazky >=0 :
        pocet_dnu += 1
        srazky_celkem += srazky
    print(srazky_celkem)
    radek = odpoved.readline()

odpoved.close()

print(srazky_celkem/pocet_dnu)