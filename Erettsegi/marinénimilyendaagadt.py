hetek = [95.5,94.3,94.4,93.3,93.8,92.9]
cél = 93.5

print("Hetek száma: ",len(hetek))
print("Elérni kívánt testtömeg (kg): ", cél)

hétsz = 1
for hét in hetek:
    print(hétsz,". héten:",hét)
    hétsz += 1
    
elért = 1
for hét2 in hetek:
    if hét2 <= cél:
        break
    else:
        elért += 1 
        pass
print(f"Mari néni a(z){elért}. héten érte el a célt" )

dagi = 0
for i in hetek(1, len(hetek) - 1):
    if hetek[i] > hetek[i-1]:
        dagi += 1