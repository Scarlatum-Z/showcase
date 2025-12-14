#bibliothek.py

from urllib.request import urlopen

BIB = {'c': ('http://www.textfiles.com/occult/ROSICRUCIAN/ros_cosm.txt',
             'cosmology'),
        'e': ('http://www.textfiles.com/occult/ROSICRUCIAN/gordon.txt',
             'eulogy'),
        'tit': ('http://www.textfiles.com/occult/ROSICRUCIAN/ros_ti.txt',
             'initiation')
             }

def lesen(url):
    with urlopen(url) as stream:
        rohdaten = stream.read()
    text = rohdaten.decode()

    zeilen = text.split('\n')
    for i in range(0, len(zeilen), 20):c
        for j in range(i, min(i+20, len(zeilen))):
            print(zeilen[j])

        if i + 20 < len(zeilen):
            weiter = input('Drücke ENTER für mehr, oder Q zum beenden')
            if weiter.lower() == 'q':
                break
    print()
    print(text)
    print()

def auswahlmenue():
    print('TEXTE:')
    print("___________________")

    for schlüssel in BIB.keys():
        url,titel = BIB[schlüssel]
        print(schlüssel, ': ' + titel)
    print('e: Ende')

# MAINLOOP
auswahl = 'x'
auswahlmenue()  # Zeige das Menü einmal
while auswahl != 'e':  # ✅ Verwende auswahl statt menue
    auswahl = input('Auswahl: ')
    if auswahl in BIB.keys():
        url, titel = BIB[auswahl]
        lesen(url)

print('Bis Bald')
