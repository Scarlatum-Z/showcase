## Logbuch.py

from time import asctime

Pfad = 'log.txt'
Menue = '''
n: neuer Eintrag
l: Eintrag lesen
e: schließen
'''

def eintragen():
    with open(Pfad, 'a') as logbuch:
        eintrag = asctime()
        eintrag += input(" Neuer Eintrag:")
        logbuch.write( eintrag +  '\n' )

def lesen():
    with open(Pfad, 'r') as logbuch:
        text = logbuch.read()
        print(text)


auswahl = 'x'
while auswahl != 'e':
    print('MENUE')
    auswahl = input('Auswahl: ')

    if auswahl == 'n':
        eintragen()
    elif auswahl == 'l':
        lesen()

print ('ciao')
input()