""" kirjutame koos programmi, mis küsib kasutajalt, mis päev on homme(tööpäev või puhkepäev), ning väljastab vastuse põhjal sobiva sõnumi.
Kasutaja sisestab ühe sõna:
"tööpäev"
või "puhkepäev" 
Kui sisestus on "tööpäev", siis kuvatakse tekst:
"Ma lähen magama, head ööd!"
Kui sisestus on "puhkepäev", siis kuvatakse tekst:
"Veel üks osa netflixist!"
"""

#alusta programmi.
#küsi kasutajalt "Mis päev on homme?" (tööpäev/puhkepäev)
#salvest vastus muutujasse day.
#Kui day on võrdne sõnaga tööpaev, siis väljasta ekraanile: "Ma lähen magama, head ööd."
#Muidu, kui day on võrdne sõnaga puhkepäev, siis väljastan ekraanile: "Veel üks osa Netflixist!"
#Muidu (kui sisestus ei olnud õige), siis väljasta ekraanile: "Vale väärtus"
#lõpeta programm.

""" day = input("Mis päev on homme? (tööpäev/puhkepäev):")
if day == "tööpäev":
    print("Ma lähen magama, head ööd!")
elif day == "puhkepäev":
    print("Veel üks osa Netflixist!")
else: 
    print("Vale väärtus") """


#finantsnõustaja
""" Sa tahad osta endale uue iPhone 17 Pro, aga sa oled otsustanud, et krediiti sa ei võta. Selle asemel oled sa palkanud range ja vastutustundliku finantsnõustaja programmi kujul.
see programm:
-küsib, kui palju sul on praegu raha,
-võrdleb seda iPhone 17 Pro hinnaga (näiteks 2500€),
-ja annab sulle täiesti ratsionaalse, emotsioonideta soovituse """

""" print("Tere tulemast programmi 'Finantsnõustaja'!")
print("Sinu isiklik nõustaja ei tee emotsionaalseid oste.")
money = int(input("Kui palju raha sul praegu on?"))
if money < 2500:
    print("Sul pole piisavalt raha, ole kannatlik ja kogu edasi.")
elif money == 2500:
    print("Palju õnne, saad osta uue iPhone 17 Pro sularahas!")
else:
    print("Saad osta iPhone 17 Pro ning sul jääb raha ülegi!")
 """

#sammulugeja
""" Sul on eesmärk teha iga päev 10 000 sammu, programm küsib kasutajalt, mitu sammu ta on juba teinud, arvutab täitmise protsendi ja annab tagasisidet.
-Kui protsent < 50: "Alles poolel teel, liigu edasi!"
-Kui protsent < 75: "Tubli, oled peaaegu kohal!"
-Kui protsent >= 100: "Palju õnne, oled oma eesmärgi täitnud!" """

goal = 10000
steps = int(input("Mitu sammu sa oled täna teinud?:"))
percent = (steps/goal) * 100
print(f"{percent}%")
if percent < 50:
    print("Alles poolel teel, liigu edasi.")
elif percent < 75:
    print("Tubli, oled juba peaaegu kohal!")
elif percent < 100:
    print("Suurepärane, oled peaaegu kohal!")
else:
    print("Palju õnne, olete oma eesmärgi täitnud!")