def szallitas():
    # 1. feladat: Tárgyak tömegének tárolása
    tomegek = [16, 8, 9, 4, 3, 2, 4, 7, 7, 12, 3, 5, 4, 3, 2]
    
    # 2. feladat: Össztömeg meghatározása
    ossztomeg = sum(tomegek)
    print("2. feladat: Az össztömeg:", ossztomeg, "kg")
    
    # 3. feladat: Dobozok számának és tömegeinek meghatározása
    dobozok = []
    aktualis_doboz = []
    aktualis_tomeg = 0
    max_tomeg = 20
    
    for tomeg in tomegek:
        if aktualis_tomeg + tomeg > max_tomeg:
            dobozok.append(sum(aktualis_doboz))
            aktualis_doboz = []
            aktualis_tomeg = 0
        
        aktualis_doboz.append(tomeg)
        aktualis_tomeg += tomeg
    
    if aktualis_doboz:
        dobozok.append(sum(aktualis_doboz))
    
    print("3. feladat: Dobozok száma:", len(dobozok))
    print(" ".join(map(str, dobozok)))

if __name__ == "__main__":
    szallitas()
