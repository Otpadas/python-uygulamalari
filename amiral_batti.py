import random

print("=" * 40)
print("              AMİRAL BATTI")
print("=" * 40)

harfler = "ABCDEF"
boyut = 6
gemiler = [("Kruvazör", 3), ("Muhrip", 2), ("Denizaltı", 2)]

isim = input("Kaptanın adı: ").strip()
if isim == "":
    isim = "Kaptan"

deniz = []
for i in range(boyut):
    satir = []
    for j in range(boyut):
        satir.append("~")
    deniz.append(satir)

dolu = set()
konumlar = []

for ad, uzunluk in gemiler:
    while True:
        yon = random.choice(["yatay", "dikey"])
        yer = set()

        if yon == "yatay":
            s = random.randint(0, boyut - 1)
            k = random.randint(0, boyut - uzunluk)
            for n in range(uzunluk):
                yer.add((s, k + n))
        else:
            s = random.randint(0, boyut - uzunluk)
            k = random.randint(0, boyut - 1)
            for n in range(uzunluk):
                yer.add((s + n, k))

        if len(yer & dolu) == 0:
            break

    dolu = dolu | yer
    konumlar.append(yer)

atislar = set()
hak = 22
isabet = 0
batan = 0
ipucu_alindi = False

print(f"\nHoş geldin {isim}! Denizde {len(gemiler)} gemi saklı:")
for ad, uzunluk in gemiler:
    print(f"- {ad} ({uzunluk} kare)")
print("Atış için B3 gibi yaz. İpucu: ?  Çıkış: q")

while hak > 0 and batan < len(gemiler):
    print()
    print("   1 2 3 4 5 6")
    for i in range(boyut):
        print(harfler[i], end="  ")
        for j in range(boyut):
            print(deniz[i][j], end=" ")
        print()
    print(f"Kalan atış: {hak}  Batan gemi: {batan}/{len(gemiler)}")

    atis = input("Atış: ").strip().upper()

    if atis == "Q":
        print("Savaştan çekildin.")
        break

    if atis == "?":
        if ipucu_alindi:
            print("İpucu hakkını zaten kullandın.")
        elif hak <= 2:
            print("İpucu için yeterli atışın yok.")
        else:
            kalan = list(dolu - atislar)
            hedef = random.choice(kalan)
            print(f"İpucu: {harfler[hedef[0]]} satırında bir gemi parçası var. (2 atış gitti)")
            ipucu_alindi = True
            hak -= 2
        continue

    if len(atis) != 2 or atis[0] not in harfler or atis[1] not in "123456":
        print("Geçersiz koordinat. Örnek: B3")
        continue

    nokta = (harfler.index(atis[0]), int(atis[1]) - 1)

    if nokta in atislar:
        print("Buraya zaten ateş ettin.")
        continue

    atislar.add(nokta)
    hak -= 1
    s, k = nokta

    if nokta in dolu:
        deniz[s][k] = "X"
        isabet += 1
        print("İSABET!")

        for i in range(len(gemiler)):
            if nokta in konumlar[i] and len(konumlar[i] - atislar) == 0:
                batan += 1
                print(f"{gemiler[i][0]} battı!")
    else:
        deniz[s][k] = "o"
        print("Karavana...")

for s, k in dolu - atislar:
    deniz[s][k] = "G"

print()
print("=" * 40)
print("              SAVAŞ RAPORU")
print("=" * 40)
print("   1 2 3 4 5 6")
for i in range(boyut):
    print(harfler[i], end="  ")
    for j in range(boyut):
        print(deniz[i][j], end=" ")
    print()
print("X: isabet  o: karavana  G: bulunamayan")
print()

puan = isabet * 20
if batan == len(gemiler):
    puan += hak * 10
    print(f"Tebrikler {isim}, bütün filoyu batırdın!")
else:
    print(f"{isim}, {len(gemiler) - batan} gemi elinden kaçtı.")

print("Yapılan atış:", len(atislar))
print("İsabet:", isabet)
if len(atislar) > 0:
    print(f"İsabet oranı: %{isabet / len(atislar) * 100:.1f}")
print("Puan:", puan)
