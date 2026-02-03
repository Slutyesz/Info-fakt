import csv
import re
import datetime

def str_to_int(s):
    if s is None:
        return None
    s.strip()
    if s == '' or s.lower() == 'n/a':
        return None
    
    szamok = re.sub(r'[^\d]','',s)
    return int(szamok) if szamok else None


adatok = []

with open(r"Python\Info_fakt\unclean\unclean_focus.csv", "r", encoding="utf-8", newline='') as be:
    reader = csv.reader(be, delimiter=',', quotechar='"')
    next(reader, None) 
    for row in reader:
        infos = {}
        if len(row) < 11:
            row += [''] * (11 - len(row))
        infos["model"] = row[0].strip()
        infos["year"] = row[1].strip()
        infos["price"] = str_to_int(row[2].strip())
        infos["transmission"] = row[3].strip()
        infos["mileage"] = str_to_int(row[4].strip())
        infos["fuel_type"] = row[5].strip()
        infos["engine_size"] = row[6].strip()
        infos["mileage2"] = str_to_int(row[7].strip())
        infos["fuel_type2"] = row[8].strip()
        infos["engine_size2"] = row[9].strip()
        infos["reference"] = row[10].strip()
        adatok.append(infos)



# for idx, item in enumerate(adatok[0]):
#     print(f"Index {idx}: {item} ({type(item).__name__})")


#1. Feladat: Adjuk meg a legrégebbi és a legújabb autó hirdetésének azonosítóját (reference).
print("1. Feladat")

year_refs = []

for idx, d in enumerate(adatok):
    y = d.get("year","").strip()
    try:
        y_int = int(y)
    except Exception:
        continue
    year_refs.append((y_int, idx, d.get("reference", "").strip()))

if year_refs:
    year_refs.sort(key=lambda x: x[0])
    oldest_year, _, oldest_ref = year_refs[0]
    newest_year, _, newest_ref = year_refs[-1]
    print(f"A legrégrebbi autó hirdetésének azonosítója: {oldest_ref}")
    print(f"A legujabb autó hirdetésének azonosítója: {newest_ref}")
else: print("hiba?")


#2. Feladat: Melyik a legdrágább autó? (model, évjárat, ár, hirdeetés azonosító)
print("\n2. Feladat")

ár = 0
legdrágább_idx = 0
futó_idx = 0 

for legdragabb in adatok:
    try:
        if legdragabb["price"] > ár:
            ár = legdragabb["price"]
            legdrágább_idx = futó_idx
    except Exception:
        continue
    futó_idx += 1

print(f"A legdrágább autó adatai: model: {adatok[legdrágább_idx]['model']}, évjárat: {adatok[legdrágább_idx]['year']}, ár: {ár}, hirdetés azonosító: {adatok[legdrágább_idx]['reference']}")

#3. Feladat: Összesen hány autó szerepel a listában?
print("\n3. Feladat")

auto_db = sum(1 for d in adatok if d.get("model") or d.get("reference"))

print(f"{auto_db} db autó van a listában.")


#4. Feladat: Az autók hány százaléka dízel?
print("\n4. Feladat")

diesel_count = 0
petrol_count = 0
valid_count = 0

for d in adatok:
    f1 = (d.get("fuel_type") or "").strip().lower()
    f2 = (d.get("fuel_type2") or "").strip().lower()

    # ha nincs egyik mezőben sem érték, kihagyjuk
    if not f1 and not f2:
        continue

    valid_count += 1

    if f1 == "diesel" or f2 == "diesel":
        diesel_count += 1
    elif f1 == "petrol" or f2 == "petrol":
        petrol_count += 1
    # egyéb üzemanyag-típusok külön kezelhetők itt

if valid_count:
    print(f"Diesel: {diesel_count} ({diesel_count/valid_count*100:.1f}%)")
else:
    print("Nincs érvényes üzemanyag adat.")      


#5. Feladat: Mekkora volt az autók átlagos éves futásteljesítménye?

current_year = datetime.datetime.now().year

annual_list = []
for d in adatok:
    mileage = d.get("mileage")
    year_str = (d.get("year") or "").strip()
    try:
        year = int(year_str)
    except Exception:
        continue
    if mileage is None:
        continue
    age = current_year - year
    if age <= 0:
        continue
    annual_list.append(mileage / age)

print("\n5. Feladat")
if annual_list:
    avg_annual = sum(annual_list) / len(annual_list)
    print(f"Az autók átlagos éves futásteljesítménye: {avg_annual:.1f} km/év")
else:
    print("Nincs elegendő adat az éves futásteljesítmény kiszámításához.")


#6. Feladat: Automata váltós vagy kéziváltósból van több?
print("\n6. Feladat")

automata_db = 0
kézi_db = 0

for d in adatok:
    trans = (d.get("transmission") or "").strip().lower()
    if not trans:
        continue
    
    if "auto" in trans:
        automata_db += 1
    elif "man" in trans:
        kézi_db += 1

if automata_db > kézi_db:
    print(f"Több az automata: {automata_db} db")
elif kézi_db > automata_db:
    print(f"Több a kézi: {kézi_db} db")
else:
    print(f"Ugyanannyi automata és kézi: {automata_db} db")
