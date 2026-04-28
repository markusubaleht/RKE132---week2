""" alusta programmi
küsi nime
küsi sugu
kui sugu on m, vasta "Tere, härra [perekonnanimi]!"
kui sugu on n, vasta "Tere, proua [perekonnanimi]!"
kui sugu ei ole m/n, vasta "Tere tulemast, [perekonnanimi]!"
lõpeta programm
 """

nimi = input("Mis on sinu perekonnanimi?:")
sugu = input("Mis on sinu sugu? (m/n):")
if sugu == "m":
    print("Tere, härra " + nimi + "!")
elif sugu == "n":
    print("Tere, proua " + nimi + "!")
else:
    print("Tere tulemast, " + nimi + "!")