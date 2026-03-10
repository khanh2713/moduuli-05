luvut = []

while True:
    syote = input("Anna luku (tyhjä merkkijono lopettaa): ")


    if syote == "":
        break


    try:
        luku = float(syote)
        luvut.append(luku)
    except ValueError:
        print("Virhe: Syötä vain numeroita!")


luvut.sort(reverse=True)


print("\nViisi suurinta lukua ovat:")

for luku in luvut[:5]:
    print(luku)