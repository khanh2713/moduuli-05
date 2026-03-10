import random

maara = int(input("Kuinka monta noppaa heitetään? "))
summa = 0

for i in range(maara):
    heitto = random.randint(1, 6)
    summa += heitto

print(f"Noppien silmälukujen summa on: {summa}")