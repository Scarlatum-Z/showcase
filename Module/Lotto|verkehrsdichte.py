### Lotto-Zahlen: Programm das die Ziehung der Lottozahlen simuliert 
from itertools import count
from random import sample, choice
import time
import keyboard



"""

def Ausschüttung():
    Simulation einer Lottoziehung

    zahlen_pool = list(range(1,50))
    gewinnzahlen = sample(zahlen_pool,6)
    super_zahl = choice(list(range(10)))

    return gewinnzahlen, super_zahl

gewinnzahlen, super_zahl = Ausschüttung()
print(f"Die gezogenen Zahlen sind: {gewinnzahlen}")
print(f"Die gezogenen Superzahlen sind: {super_zahl}")

"""
### Verkehrsdichtezählung: Ein programm dass während Input entgegennimmt (Initialen der Fahrzeuge) diese Zählt und anschließend ausgibt:

def Verkehrsdichte():
    """
    Verkehrsdichtezählung mit Tastaturüberwachung für 60 Sekunden
    Drücke 'f' für Fahrrad, 'a' für Auto, 'p' für Person
    """

    counts = {"fahrrad": 0,
              "person": 0,
              "auto": 0}

    start_time = time.time()
    print("Verkehrsdichtezählung gestartet! 60 Sekunden...")
    print("Drücke: 'f' für Fahrrad, 'a' für Auto, 'p' für Person")

    while time.time() - start_time < 60:
        if keyboard.is_pressed('f'):
            counts["fahrrad"] += 1
            print(f"Fahrrad gezählt! Gesamt: {counts}")
            time.sleep(0.3)  # Verhindert mehrfaches Zählen

        elif keyboard.is_pressed('a'):
            counts["auto"] += 1
            print(f"Auto gezählt! Gesamt: {counts}")
            time.sleep(0.3)

        elif keyboard.is_pressed('p'):
            counts["person"] += 1
            print(f"Person gezählt! Gesamt: {counts}")
            time.sleep(0.3)

    print("\nDie 60 Sekunden sind abgelaufen. Zählung beendet.")
    print(f"Endergebnis:")
    print(f"Fahrräder: {counts['fahrrad']}")
    print(f"Autos: {counts['auto']}")  
    print(f"Personen: {counts['person']}")
    print(f"Gesamt: {sum(counts.values())}")
    
    return counts

ergebnis = Verkehrsdichte()
print(f"Das Endergebnis der Zählung ist: {ergebnis}")



