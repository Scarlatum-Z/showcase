import random, time

print("Multipliziere MENSCH!!!! JETZT!!!! \n _____________________" )
startzeit = time.time

for i in range(5):
    a = random.randint(1,20)
    b = random.randint(1,10)

    ergebnis =-1 

    while ergebnis != a*b:
        prompt = str(a) + '*' + str(b) + ' = ' 
        ergebnis = int(input(prompt))
        if ergebnis == a * b:
            print("Korrekt Mensch")
        else:
            print("HAHAHA Versuche es erneut:")


zeit = round(time.time() - startzeit)
print("für die Aufgaben haben sie \n",  zeit, "\nSekunden benötigt")
