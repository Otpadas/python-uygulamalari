import random

print("=" * 45)
print("             ZİNDAN ENVANTERİ")
print("=" * 45)

esyalar = {
    "Küçük İksir": (20, "iksir", 25),
    "Büyük İksir": (45, "iksir", 60),
    "Demir Kılıç": (80, "silah", 12),
    "Gölge Hançeri": (130, "silah", 20),
    "Tahta Kalkan": (50, "zırh", 8),
    "Ejderha Pulu": (200, "hazine", 0)
}
market = ("Küçük İksir", "Büyük İksir", "Demir Kılıç", "Tahta Kalkan")

isim = input("Kahramanın adı: ").strip()
if isim == "":
    isim = "Gezgin"

canta = {"Küçük İksir": 1}
kapasite = 8
altin = 100
max_can = 100
can = max_can
sandik = 6
acilan = 0

while can > 0:
    print()
    print(f"{isim} | Can: {can}/{max_can} | Altın: {altin} | Çanta: {sum(canta.values())}/{kapasite}")
    print("1 - Çantaya bak")
    print("2 - Marketten al")
    print("3 - Eşya sat")
    print(f"4 - Sandık aç (kalan: {sandik})")
    print("5 - İksir iç")
    print("6 - Zindandan çık")

    secim = input("Seçimin: ").strip()

    if secim == "1":
        if len(canta) == 0:
            print("Çantan bomboş.")
        for ad, adet in canta.items():
            fiyat, tur, deger = esyalar[ad]
            print(f"{ad:<15} x{adet}  [{tur}]  satış: {fiyat // 2} altın")

    elif secim == "2":
        for i, ad in enumerate(market, 1):
            print(f"{i} - {ad:<15} {esyalar[ad][0]} altın")

        no = input("Hangisini alacaksın? ").strip()
        if not no.isdigit() or int(no) < 1 or int(no) > len(market):
            print("Satıcı sana garip garip baktı.")
            continue

        ad = market[int(no) - 1]
        fiyat = esyalar[ad][0]

        if altin < fiyat:
            print("Altının yetmiyor.")
        elif sum(canta.values()) >= kapasite:
            print("Çantanda yer yok.")
        else:
            altin -= fiyat
            canta[ad] = canta.get(ad, 0) + 1
            print(f"{ad} alındı.")

    elif secim == "3" or secim == "5":
        uygun = []
        for ad in canta:
            if secim == "3" or esyalar[ad][1] == "iksir":
                uygun.append(ad)

        if len(uygun) == 0:
            print("Çantanda uygun bir eşya yok.")
            continue

        if secim == "5" and can == max_can:
            print("Canın zaten dolu.")
            continue

        for i, ad in enumerate(uygun, 1):
            print(f"{i} - {ad} x{canta[ad]}")

        no = input("Hangisi? ").strip()
        if not no.isdigit() or int(no) < 1 or int(no) > len(uygun):
            print("Geçersiz seçim.")
            continue

        ad = uygun[int(no) - 1]
        fiyat, tur, deger = esyalar[ad]

        if secim == "3":
            altin += fiyat // 2
            print(f"{ad} satıldı, {fiyat // 2} altın kazandın.")
        else:
            can = min(max_can, can + deger)
            print(f"{ad} içtin. Canın {can} oldu.")

        canta[ad] -= 1
        if canta[ad] == 0:
            canta.pop(ad)

    elif secim == "4":
        if sandik == 0:
            print("Açılacak sandık kalmadı.")
            continue

        sandik -= 1
        acilan += 1
        zar = random.randint(1, 10)

        if zar <= 3:
            koruma = 0
            for ad, adet in canta.items():
                if esyalar[ad][1] == "zırh":
                    koruma += esyalar[ad][2] * adet
            hasar = max(5, random.randint(20, 45) - koruma)
            can -= hasar
            print(f"Sandık canavar çıktı! {hasar} hasar aldın.")
        elif zar <= 6:
            bulunan = random.randint(20, 70)
            altin += bulunan
            print(f"Sandıktan {bulunan} altın çıktı.")
        else:
            ad = random.choice(list(esyalar.keys()))
            print(f"Sandıktan {ad} çıktı!")
            if sum(canta.values()) >= kapasite:
                print("Ama çantan dolu, orada bırakmak zorunda kaldın.")
            else:
                canta[ad] = canta.get(ad, 0) + 1

    elif secim == "6":
        break

    else:
        print("Geçersiz seçim.")

print()
print("=" * 45)
print("               MACERA ÖZETİ")
print("=" * 45)

if can <= 0:
    print(f"{isim} zindanda düştü. Altınların yarısı kayboldu.")
    altin = altin // 2
else:
    print(f"{isim} zindandan sağ çıktı!")

servet = altin
guc = 0
for ad, adet in canta.items():
    fiyat, tur, deger = esyalar[ad]
    servet += fiyat // 2 * adet
    if tur == "silah" and deger > guc:
        guc = deger

print("Açılan sandık:", acilan)
print("Kalan altın:", altin)
print("En güçlü silahın gücü:", guc)
print("Toplam servet (eşyalar dahil):", servet)

if can > 0 and servet >= 350:
    print("Unvan: Zindan Zengini")
elif can > 0 and servet >= 150:
    print("Unvan: Tecrübeli Maceracı")
else:
    print("Unvan: Acemi")
