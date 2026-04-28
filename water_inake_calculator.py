""" alusta programmi
küsi "Mitu klaasi vett oled sa täna joonud"
goal on 2000
klaas on 250
arvuta protsent((arv*klaas)/goal) * 100
väljasta tehtud protsent
Kui protsent < 50: väljasta: „Joo rohkem vett, keha vajab seda!“
Kui protsent < 100: väljasta: „Tubli, jätka samas vaimus!“
Kui protsent ≥ 100: väljasta: „Suurepärane, oled oma päevase eesmärgi täitnud!“
lõpeta programm """

goal = 2000
klaas = 250
arv = int(input("Mitu klaasi vett sa oled täna joonud?:"))
percent = ((arv*klaas)/goal) * 100
print(f"{percent}%")
if percent < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif percent < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")