#wortschatz.py


# Einlesen
PFAD = 'faust.txt'
f = open(PFAD, mode="r", encoding="utf-8")
text = f.read()
f.close()


#Verarbeitung des Texts: kleinschreibung bzw. normierung, austauschen von Zeichen durch leerzeichen, aufteilung des Texts als eine Liste, anordung als Menge
text = text.lower()
for p in ".,:-?!;()_/[]":
    text = text.replace(p,' ')
wortliste = text.split()
wortmenge = set(wortliste)


# ausgabe 
print("Wörteer insgesamt:", len(wortliste))
print("Unterschiedliche Wörter:", len(wortmenge))

print(list(wortliste)[:50])
