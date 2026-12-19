import random

kelimeler = ["PYTHON", "KLAVYE", "ALGORİTMA", "DEĞİŞKEN", "DÖNGÜ", "LİSTE", "BİLGİSAYAR", "MÜHENDİS"]
ipuclari = ["Bir programlama dili", "Yazı yazmaya yarar", "Problemin çözüm adımları",
            "Değeri değişebilen şey", "for ve while", "Köşeli parantezle yazılır",
            "Bunu şu an kullanıyorsun", "Bölümün sonunda olacağın şey"]

adam = ["", " O", " O\n |", " O\n/|", " O\n/|\\", " O\n/|\\\n/", " O\n/|\\\n/ \\"]

skorlar = []
kazanilan = 0
oynanan = 0

print("*" * 40)
print("         ADAM ASMACA - LİSTE SÜRÜMÜ")
print("*" * 40)

isim = input("Adın: ").strip().title()
if isim == "":
    isim = "Oyuncu"

while True:
    sira = random.randint(0, len(kelimeler) - 1)
    kelime = kelimeler[sira]
    ipucu = ipuclari[sira]

    gizli = []
    for harf in kelime:
        gizli.append("_")

    denenenler = []
    yanlislar = []
    hak = 6
    ipucu_alindi = False

    oynanan += 1
    print(f"\n{oynanan}. tur başladı! Kelime {len(kelime)} harfli.")

    while hak > 0 and "_" in gizli:
        print()
        print(adam[6 - hak])
        print(" ".join(gizli))
        print("Yanlış harfler:", ", ".join(yanlislar))
        print("Kalan hak:", hak)

        tahmin = input("Harf ya da kelime (ipucu için ?): ").strip()
        tahmin = tahmin.replace("i", "İ").upper()

        if tahmin == "?":
            if ipucu_alindi:
                print("İpucunu zaten aldın:", ipucu)
            else:
                print("İpucu:", ipucu)
                print("İpucu 1 hakkına mal oldu.")
                ipucu_alindi = True
                hak -= 1
            continue

        if len(tahmin) == 0 or not tahmin.isalpha():
            print("Sadece harf girmelisin.")
            continue

        if len(tahmin) > 1:
            if tahmin == kelime:
                for i in range(len(kelime)):
                    gizli[i] = kelime[i]
            else:
                print("Yanlış kelime! 2 hak gitti.")
                hak -= 2
            continue

        if tahmin in denenenler:
            print("Bu harfi zaten denedin.")
            continue

        denenenler.append(tahmin)

        if tahmin in kelime:
            adet = kelime.count(tahmin)
            for i in range(len(kelime)):
                if kelime[i] == tahmin:
                    gizli[i] = tahmin
            print(f"Doğru! Kelimede {adet} tane {tahmin} var.")
        else:
            yanlislar.append(tahmin)
            hak -= 1
            print("Yok!")

    if "_" not in gizli:
        puan = hak * 10 + len(kelime) * 5
        if not ipucu_alindi:
            puan += 20
        kazanilan += 1
        print(f"\nTebrikler {isim}! Kelime: {kelime}")
        print("Bu turun puanı:", puan)
    else:
        puan = 0
        print(adam[6])
        print("Asıldın! Kelime", kelime, "idi.")

    skorlar.append(puan)

    kelimeler.pop(sira)
    ipuclari.pop(sira)

    if len(kelimeler) == 0:
        print("\nTüm kelimeler bitti!")
        break

    devam = input("\nBir tur daha? (e/h): ").strip().lower()
    if devam != "e":
        break

print()
print("=" * 40)
print(f"{isim} için oyun özeti")
print("=" * 40)
for i, s in enumerate(skorlar, 1):
    print(f"{i}. tur: {s} puan")
print("Oynanan tur:", oynanan)
print("Kazanılan tur:", kazanilan)
print("Toplam puan:", sum(skorlar))
print("En iyi tur puanı:", max(skorlar))
print(f"Başarı oranı: %{kazanilan / oynanan * 100:.1f}")

if kazanilan == oynanan:
    print("Unvan: Kelime Ustası")
elif kazanilan >= oynanan / 2:
    print("Unvan: Fena Değil")
else:
    print("Unvan: Çaylak")
