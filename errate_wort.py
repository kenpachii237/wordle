import os
import random as rd

# Pfad zur woerter.txt relativ zur aktuellen Python-Datei
pfad = os.path.join(os.path.dirname(__file__), "woerter.txt")

# Datei öffnen, Zeilen einlesen und Zeilenumbrüche entfernen
with open(pfad, "r", encoding="utf-8") as datei:
    woerter = datei.read().splitlines()

# Zufälliges Wort auswählen
zufallswort = rd.choice(woerter)

leben = 10
muster = ["_"] * len(zufallswort)

while leben > 0:
    buchstabe = input("Geben Sie ein Buchstabe ein: ").lower()

    if buchstabe in muster:
        print(f"Du hast den Buchstaben '{buchstabe}' schon eingegeben")

    if buchstabe in zufallswort.lower() and buchstabe not in muster:
        print("Richtig")

        for index, zeichen in enumerate(zufallswort):
            if zeichen.lower() == buchstabe:
                muster[index] = buchstabe

    if buchstabe not in zufallswort.lower():
        print("Falsch")
        leben -= 1

    print("".join(muster))
    print(f"Verbleibende Leben: {leben}")
    print("-" * 20)

    if "_" not in muster:
        print("Glückwunsch, du hast gewonnen!")
        break

    if leben == 0 and "_" in muster:
        print(f"Leider hast du verloren... Das Wort war: {zufallswort}")
