import csv
from datetime import datetime
import os

adatok = []

with open(r"Python\Info_fakt\customer\customers-100.csv", "r",encoding="utf-8", newline='') as be:
    reader = csv.reader(be,delimiter=",")
    next(reader, None)
    for line in reader:
        col = {}

        if not any(cell.strip() for cell in line):
            continue

        if len(line) < 12:
            line += [''] * (12 - len(line))

        col["index"] = line[0].strip()
        col["customer_id"] = line[1].strip()
        col["first_name"] = line[2].strip()
        col["last_name"] = line[3].strip()
        col["company"] = line[4].strip()
        col["city"] = line[5].strip()
        col["country"] = line[6].strip()
        col["phone_1"] = line[7].strip()
        col["phone_2"] = line[8].strip()
        col["email"] = line[9].strip()
        col["subscription_date"] = line[10].strip()
        col["website"] = line[11].strip()
        adatok.append(col)

# print(adatok)


#1. Feladat: Adatok Importálása
print("1. Feladat")
print("Adatok betöltve." if adatok else "Nincsenek adatok betöltve.")


#2. Feladat: Számoljuk meg hány ügyfél van!
print("\n2. Feladat")
print(f"Az ügyfelek száma: {len(adatok)}")


#3. Feladat: Írassuk ki országonként a legrégebbi és legújabb ügyfél nevét és a cégét (Company)
print("\n3. Feladat")

# coutries_and_dates_min = []
# coutries_and_dates_max = []

# for row in adatok:
#     countries = {}

#     if row["country"] in coutries_and_dates_min:
#         if coutries_and_dates_min["subscription_date"] < row["subscription_date"]:
#             pass
#     else:
#         countries["country"] = row["country"]
#         countries["subscription_date"] = row["subscription_date"]
#         countries["company"] = row["company"]


countries = {}

for d in adatok:
    country = (d.get("country") or "").strip()
    date_str = (d.get("subscription_date") or "").strip()
    if not country or not date_str:
        continue
    try:
        date = datetime.strptime(date_str, "%Y-%m-%d").date()
    except Exception:
        continue

    name = f"{d.get('first_name','').strip()} {d.get('last_name','').strip()}"
    company = d.get("company","").strip()
    info = {"date": date, "name": name, "company": company}

    if country not in countries:
        countries[country] = {"min": info, "max": info}
    else:
        if date < countries[country]["min"]["date"]:
            countries[country]["min"] = info
        if date > countries[country]["max"]["date"]:
            countries[country]["max"] = info


for country in sorted(countries.keys()):
    mn = countries[country]["min"]
    mx = countries[country]["max"]
    print(f"\n{country}:")
    print(f"  Legrégebbi: {mn['name']} — {mn['company']} ({mn['date']})")
    print(f"  Legújabb:   {mx['name']} — {mx['company']} ({mx['date']})")


#4. Feladat: Írassuk ki, hogy országonként hány ügyfél van!
print("\n4. Feladat")

customer_by_country = {}

for custom in adatok:
    country = (custom.get("country") or "").strip()
    if not country:
        continue

    if country not in customer_by_country:
        customer_by_country[country] = {"country": country, "count": 1}
    
    else:
        customer_by_country[country]["count"] += 1

for country in sorted(customer_by_country.keys()):
    country_name = customer_by_country[country]["country"]
    customer_count = customer_by_country[country]["count"]
    print(f"{country_name}: {customer_count} db")


#5. Feladat: Készítsünk országonként külön csv fájlt. Mindegyikbe kerüljön bele a fejléc és az adott országban lévő ügyfelek adatai.
print("\n5. Feladat")

out_dir = "by_country"
os.makedirs(out_dir, exist_ok=True)

header = ["Index","Customer Id","First Name","Last Name","Company","City","Country","Phone 1","Phone 2","Email","Subscription Date","Website"]

key_map = {
    "Index": "index",
    "Customer Id": "customer_id",
    "First Name": "first_name",
    "Last Name": "last_name",
    "Company": "company",
    "City": "city",
    "Country": "country",
    "Phone 1": "phone_1",
    "Phone 2": "phone_2",
    "Email": "email",
    "Subscription Date": "subscription_date",
    "Website": "website"
}

by_country = {}

for c in adatok:
    country = (c.get("country") or "").strip()
    
    if not country:
        continue
    by_country.setdefault(country, []).append(c)


for country, rows in by_country.items():
    fname = f"{country}.csv"
    path = os.path.join(out_dir,fname)
    with open(path,"w",encoding="utf-8",newline='') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        for r in rows:
            row = [r.get(key_map[h], "") for h in header]
            writer.writerow(row)


#6. Feladat: Hol regisztrált a legrégebbi és a legújabb ügyfél (ország, város, regisztráció időpontja)
print("\n6. Feladat")

oldest_date = None
oldest_info = None
newest_date = None
newest_info = None

for leg in adatok:
    date = (leg.get("subscription_date") or "").strip()
    if not date:
        continue
    try:
        date = datetime.strptime(date, "%Y-%m-%d").date()
    except Exception:
        continue

    country = (leg.get("country") or "").strip()
    city = (leg.get("city") or "").strip()
    info = {"country": country, "city": city, "date": date}

    if oldest_date is None or date < oldest_date:
        oldest_date = date
        oldest_info = info

    if newest_date is None or date > newest_date:
        newest_date = date
        newest_info = info

if oldest_info:
    print(f"Legrégebbi: {oldest_info['country']}, {oldest_info['city']}, {oldest_info['date']}")
if newest_info:
    print(f"Legújabb: {newest_info['country']}, {newest_info['city']}, {newest_info['date']}")
