
kaupungit = ["Helsinki", "Tampere", "Turku", "Oulu", "Lahti"]


for i in range(5):
    nimi = input("Anna kaupungin nimi: ")
    kaupungit.append(nimi)


print("\nKaupungit ovat:")
for kaupunki in kaupungit:
    print(kaupunki)