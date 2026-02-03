# input

datas = []

"Python\Info_fakt\TRIATLON.BE.txt"

with open("Python\Info_fakt\Trianon_be.txt", "r", encoding="UTF-8") as f:
    for line in f:
        line = line.strip()
        datas.append(line)

datas[0] = int(datas[0])

for x in range(2,datas[0],4):
    for ered in range(0,2):
        datas[x+ered] = int(datas[x+ered])



versenyzok = []
ossz_ido = []

for top in range(1,datas[0],4):
    versenyzok.append(datas[top])
    ossz_ido.append(datas[top+1] + datas[top+2] + datas[top+3])

print(ossz_ido)

def atlagsebesseg(legjobb):
    idok_h = []
    def atalakit(legjobb):
        for i in range(2,len(legjobb)):
            idok_h.append(legjobb[i]/60/60)    
    print(atalakit(legjobb))

def atlagsebesseg(legjobb):
    idok_h = []
    def atalakit(legjobb):
        for ido in range(2,len(legjobb),4):
            for versenyzo in range(0,3):
                print(datas[ido+versenyzo],end=",")
                idok_h.append(round(datas[ido+versenyzo]/60/60,2))