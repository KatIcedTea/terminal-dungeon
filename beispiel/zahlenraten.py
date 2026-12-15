"""Zahlenraten: Errate eine Zahl von 1 bis 10."""

import random

geheimzahl = random.randint(1, 10)
tipp = 0

while tipp != geheimzahl:
    tipp = int(input("Zahl von 1 bis 10: "))
    if tipp < geheimzahl:
        print("Zu klein")
    elif tipp > geheimzahl:
        print("Zu groß")

print("Richtig!")
