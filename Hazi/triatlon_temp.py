datas = []

with open("Python\Info_fakt\Trianon_be.txt", "r", encoding="UTF-8") as f:
    for line in f:
        line = line.strip()
        datas.append(line)

# ellenörzés hogy minden data jó foromátumban van:

# for idx, item in enumerate(datas):
#     print(f"Index {idx}: {item} ({type(item).__name__})")


# print(datas)

for i in range(2, len(datas),4):
    for j in range(0,3):
        datas[i+j] = int(datas[i+j])

ossz_ido = []
versenyzok = []

for k in range(1, len(datas),4):
    versenyzok.append(datas[k])
    ossz_ido.append(datas[k+1] + datas[k+2] + datas[k+3])

# print(ossz_ido)
# print(versenyzok)

s_ossz = sorted(ossz_ido)
sorrend = []

for m in range(len(s_ossz)):
    indexx = ossz_ido.index(s_ossz[m])
    sorrend.append(versenyzok[indexx])
    sorrend.append(ossz_ido[indexx])

# print(sorrkend)

#2. feladat
print("\n2. feladat:\n")
helyezet = 1
for i in range(0,6,2):
    print(f"{helyezet}. {sorrend[i]}:{sorrend[i+1]}")
    helyezet += 1 

# 3. feladat
print("\n3. feladat:\n")

uszas_tav = 1.5
kerekpar_tav = 40
futas_tav = 10

elso_nev = sorrend[0]
elso_osszido = sorrend[1]

elso_index = datas.index(elso_nev)

# Úszás, kerékpár, futás ideje (percekben)
elso_uszas_ido = int(datas[elso_index + 1])
elso_kerekpar_ido = int(datas[elso_index + 2])
elso_futas_ido = int(datas[elso_index + 3])

# Átváltás órára
uszas_ora = elso_uszas_ido / 60 / 60
kerekpar_ora = elso_kerekpar_ido / 60 / 60
futas_ora = elso_futas_ido / 60 / 60

# Átlagsebességek (km/h)
uszas_seb = uszas_tav / uszas_ora
kerekpar_seb = kerekpar_tav / kerekpar_ora
futas_seb = futas_tav / futas_ora

print(uszas_seb,kerekpar_seb,futas_seb)

#4. Feladat
print("\n4. Feladat:\n")

# def ido_formatum(osszes_perc):
#     ora = osszes_perc // 3600
#     perc = (osszes_perc - ora) % 60
#     masodperc = int((osszes_perc - ora*3600 - perc)) # <- ezt itt bugfixelni
#     return f"{ora:02d}:{perc:02d}:{masodperc:02d}"

# helyezet = 1
# for i in range(0, len(sorrend), 2):
#     ido_str = ido_formatum(sorrend[i+1])
#     print(f"{helyezet}. {sorrend[i]}: {ido_str}")
#     helyezet += 1

ido_str = []

def ido_formatum2(idx):
    ido_str.append(f"{(ossz_ido[idx]//3600):02}:{(ossz_ido[idx]%60):02}:{(ossz_ido[idx]//60%60)}")
    return ido_str

for idx in range(len(ossz_ido)):
    ido_formatum2(idx)
    
print(*ido_str)


#5. Feladat
print("\n5. Feladat:\n")

ki = open("trialon.ki","w",encoding="UTF-8")

for i in range(len(versenyzok)):
    ki.write(f"{versenyzok[i]}: {ido_str[i]}\n")


#6. Feladat
print("\n6. Feladat:\n")


#7. Feladat
print("\n7. Feladat:\n")

def ido_formatum_mp(masodperc):
    ora = masodperc // 3600
    perc = (masodperc % 3600) // 60
    mp = masodperc % 60
    return f"{ora:02d}:{perc:02d}:{mp:02d}"

uszas_idok = []
kp_idok = []
futas_idok = []

for k in range(1, len(datas),4):
    uszas_idok.append(datas[k+1])
    kp_idok.append(datas[k+2])
    futas_idok.append(datas[k+3])

legjobb_u_idx = uszas_idok.index(min(uszas_idok))
legjobb_k_idx = kp_idok.index(min(kp_idok))
legjobb_f_idx = futas_idok.index(min(futas_idok))

legjobb_idok = []
legjobb_emberek = []

legjobb_idok.append(ido_formatum_mp(uszas_idok[legjobb_u_idx]))
legjobb_idok.append(ido_formatum_mp(kp_idok[legjobb_k_idx]))
legjobb_idok.append(ido_formatum_mp(futas_idok[legjobb_f_idx]))

legjobb_emberek.append(versenyzok[legjobb_u_idx])
legjobb_emberek.append(versenyzok[legjobb_k_idx])
legjobb_emberek.append(versenyzok[legjobb_f_idx])

# print(f"u:{uszas_idok},kp:{kp_idok},f:{futas_idok}")
# print(legjobb_f,legjobb_k,legjobb_u)
# print(legjobb_idok)

for i in range(3):
    ki.write(f"\n{legjobb_emberek[i]}: {legjobb_idok[i]}")