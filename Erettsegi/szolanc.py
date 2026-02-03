szavak = 0
elozo_szo = ""

while True:
    szo = input(f"{szavak + 1}, szó: ").strip().lower()

    if len(szo) != 6:
        print("A karakter száma téves!")
        break

    if szavak > 0 and szo[0] != elozo_szo[-1]:
        print("Nem illeszkedik!")
        break

    szavak += 1
    elozo_szo = szo

print(f"A helyes lépések száma: {szavak}")

if szavak <= 2:
    print("kezdő")
elif szavak <= 5:
    print("közepes")
else:
    print("haladó") 
