import csv
from collections import Counter

adatok = []

with open(r"Python\Info_fakt\products\products-100_clean.csv", "r", encoding="utf-8", newline='') as be:

    reader = csv.reader(be,delimiter=',')
    next(reader, None)
    for line in reader:
        dict = {}
         
        if not any(cell.strip() for cell in line):
           continue

        if len(line) < 13:
            line += [''] * (13 - len(line))

        dict["index"] = line[0]
        dict["name"] = line[1]
        dict["description"] = line[2]
        dict["brand"] = line[3]
        dict["category"] = line[4]
        dict["price"] = int(line[5])
        dict["currency"] = line[6]
        dict["stock"] = int(line[7])
        dict["ean"] = line[8]
        dict["color"] = line[9]
        dict["size"] = line[10]
        dict["availability"] = line[11]
        dict["internal_id"] = line[12]
        adatok.append(dict)


#1. Feladat: Töltsük be a csv fájlt egy szótárakat tartalmazó listába.
#            A szótár kulcsai legyenek az oszlop fejlécek kisbetűsen, a fejlécben szereplő esetleges szóközök helyén szerepeljen _ karakter!
print("1. Feladat")
if adatok:
    print("Adatok belötlve!")
    # print(adatok)
else:
    print("Valami hiba történt az adatok beolvasása közben.")


#2. Feladat: Írjuk ki hány termék van a fájlban!
print("\n2. Feladat")        

print(f"Adatok száma: {len(adatok)} db")


#3. Feladat: Minden terméknek van indexe. Ezek 1 és 100 közé eső egész számok. Írjuk ki a hiányzó indexeket!
print("\n3. Feladat")

indexes = []
missing_indexes = []

for midx in adatok:
    indexes.append(int(midx["index"]))

for _ in range(1,101,1):
    if _ in indexes:
        continue
    missing_indexes.append(_)

print(f"Ezek az indexek nem szerepelnek az adatokban:",*missing_indexes)


#4. Feladat: Számoljuk meg hány olyan termék van, ami 100.000 Ft-nál drágább. 
#   A táblázat az árakat amerikai dollárban tartalmazza. Számoljunk 330Ft-os dollár árfolyammal.
print("\n4. Feladat")

expensive_item_counter = 0

for line in adatok:
    if (line["price"] * 330) > 100000:
        expensive_item_counter += 1

print(f"A termékek közül {expensive_item_counter} drága termék van.")


#5. Feladat: Az elérhető termékek listáját írjuk egy külön csv fájlba, a jelenlegivel megegyező struktúrában.
#            Az elérhető termékek: in_stock, limited_stock.
print("\n5. Feladat")

header = ["Index","Name","Description","Brand","Category","Price","Currency","Stock","EAN","Color","Size","Availability","Internal ID"]

key_map = {
    "Index": "index",
    "Name": "name",
    "Description": "descrpiton",
    "Brand": "brand",
    "Category": "category",
    "Price": "price",
    "Currency": "currency",
    "Stock": "stock",
    "EAN": "ean",
    "Color": "color",
    "Size": "size",
    "Availability": "availability",
    "Internal ID": "internal_id"
}

file_name = r"Python\Info_fakt\products\available_products.csv"

with open(file_name,"w",encoding="utf-8", newline='') as ki:
    writer = csv.writer(ki)
    writer.writerow(header)
    for line in adatok:
        if line["availability"] == "in_stock" or line["availability"] == "limited_stock":
            row = [line.get(key_map[h]) for h in header]
            writer.writerow(row)
print("A file meg lett írva rengeteg félreírás után :)")


#6. Feladat: Írjuk ki, hogy kategóriánként hány kivezetett (discontinued) termék van a listában!
print("\n6. Feladat")

counts = {}
for item in adatok:
    cat = (item.get("category") or "").strip()
    if not cat:
        continue
    if item.get("availability") == "discontinued":
        counts[cat] = counts.get(cat, 0) + 1

for cat in sorted(counts):
    print(f"{cat}: {counts[cat]} db")