targyak = [16, 8, 9, 4, 3, 2, 4, 7, 7, 12, 3, 5, 4, 3, 2]

ossztomeg = sum(targyak)
print("2. feladat")
print("A tárgyak tömegének összege:", ossztomeg, "kg")

dobozok = []
aktualis_doboz = []
aktualis_tomeg = 0
max_tomeg = 20

for tomeg in targyak:
    if aktualis_tomeg + tomeg > max_tomeg:
        dobozok.append(sum(aktualis_doboz))
        aktualis_doboz = []
        aktualis_tomeg = 0

    aktualis_doboz.append(tomeg)
    aktualis_tomeg += tomeg

if aktualis_doboz:
    dobozok.append(sum(aktualis_doboz))

print("3. feladat")

print("A dobozok tartalmának tömege (kg):"," ".join(map(str, dobozok)))

print("A szükséges dobozok száma", len(dobozok))
