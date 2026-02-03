kiadas = []
with open(r"c:\Slutyesz\School\IT\Programming\Python\Erettsegi\Emelt\kiadas2.txt","r", encoding="utf-8") as ferenc:
    for line in ferenc:
        parts = line.strip().split(";")
        parts[0] = int(parts[0]) 
        parts[1] = int(parts[1])
        parts[4] = int(parts[4])
        kiadas.append(parts)

#print(kiadas)
"jegyzet magamnak hogy ne kelljen minden sornál megnézni hogy mi micsoda:"
"0. Év"
"1. Negyedév"
"2. Eredet(ma/kf)"
"3. Mű leírása"
"4. Kiadott példányszám"


print("2. feladat")
szerzo = input("Szerző:")
db = 0
for iro in kiadas:
    if szerzo in iro[3]:
        db += 1

if db > 0:
    print(f"{db} könyvkiadás")
else:
    print("Nem adtak ki.")


print("3. feladat")
maxkiad = 0
maxkiaddb = 0
for ki in kiadas:
    if ki[4] > maxkiad:
        maxkiad = ki[4]
    elif ki[4] == maxkiad:
        maxkiaddb += 1

print(f"Legnagyobb példányszám: {maxkiad}, előfordult {maxkiaddb} alkalommal.")


print("4. feladat")
for elskf in kiadas:
    if elskf[4] > 40000 and elskf[2] == "kf":
        print(f"{elskf[0]}/ {elskf[1]}. {elskf[3]}")


print("5. feladat")

# statisztika = {}
# for book in kiadas:
#     year = kiadas[0]
#     origin = kiadas[2]
#     copies = kiadas[4]

#     if year not in statisztika:
#         statisztika[year] = []
#         statisztika[year] = {
#             "ma" : {"count": 0, "total_copy": 0},
#             "kf" : {"count": 0, "total_copy": 0}
#         }
    
#     statisztika[year][origin]["count"] += 1
#     statisztika[year][origin]["total_copy"] += copies

# print("Év\tMagyar kiadás\tMagyar példányszám\tKülföldi kiadás\tKülföldi példányszám")
# for year in sorted(statisztika.keys()):
#     ma_count = statisztika[year]["ma"]["count"]
#     ma_copies = statisztika[year]["ma"]["total_copy"]
#     kf_count = statisztika[year]["kf"]["count"]
#     kf_copies = statisztika[year]["kf"]["total_copy"]
#     print(f"{year}\t{ma_count}\t{ma_copies}\t{kf_count}\t{kf_copies}")

#!!!------------------------------------------------------------!!!#
# ez itt valamiért nem akar működni, pedig elvileg jó kéne legyen  #
# to add: html file meg kiírni a statisztikát                      #
# with open("statisztika.html", "w", encoding="utf-8") as stat:    #
#!!!------------------------------------------------------------!!!#

print("6. feladat")
leiras = {}
for book in kiadas:
    description = book[3]
    if description not in leiras:
            leiras[description] = []
    leiras[description].append(book)
        
ujrairt = []
for description, editions in leiras.items():
    if len(editions) >= 3:
        first_edition = editions[0]
        first_copies = first_edition[4]
                
        larger_editions_count = 0
        for i in range(1, len(editions)):
            if editions[i][4] > first_copies:
                larger_editions_count += 1
                
        if larger_editions_count >= 2:
            ujrairt.append(description)
        
if ujrairt:
    for book_desc in ujrairt:
        print(book_desc)
else:
    print("Nincsenek ilyen könyvek.")

