print("=" * 45)
print("          ÖĞRENCİ KULÜPLERİ KAYIT")
print("=" * 45)

kulupler = {
    "Satranç": {"ECE", "CAN", "MERT"},
    "Müzik": {"CAN", "ZEYNEP", "ECE"},
    "Yazılım": {"MERT", "ELİF"},
    "Doğa Sporları": set()
}
kontenjan = {"Satranç": 5, "Müzik": 4, "Yazılım": 6, "Doğa Sporları": 3}

adlar = list(kulupler.keys())
en_fazla = 3
islemler = []

while True:
    print()
    print("1 - Kulüpleri göster")
    print("2 - Kulübe kayıt")
    print("3 - Kulüpten ayrılma")
    print("4 - İki kulübü karşılaştır")
    print("5 - Öğrenci ara")
    print("6 - Rapor ve çıkış")

    secim = input("Seçiminiz: ").strip()

    if secim == "1":
        for ad, uyeler in kulupler.items():
            print("-" * 35)
            print(f"{ad} ({len(uyeler)}/{kontenjan[ad]})")
            if len(uyeler) == 0:
                print("  Henüz üye yok.")
            else:
                print("  " + ", ".join(sorted(uyeler)))

    elif secim == "2" or secim == "3":
        ogrenci = input("Öğrenci adı: ").strip().replace("i", "İ").upper()
        if not ogrenci.replace(" ", "").isalpha():
            print("İsim sadece harflerden oluşmalı.")
            continue

        for i, ad in enumerate(adlar, 1):
            print(f"{i} - {ad}")
        no = input("Kulüp no: ").strip()
        if not no.isdigit() or int(no) < 1 or int(no) > len(adlar):
            print("Böyle bir kulüp yok.")
            continue

        kulup = adlar[int(no) - 1]

        if secim == "3":
            if ogrenci in kulupler[kulup]:
                kulupler[kulup].remove(ogrenci)
                islemler.append((ogrenci, kulup, "ayrıldı"))
                print(f"{ogrenci}, {kulup} kulübünden ayrıldı.")
            else:
                print("Bu öğrenci zaten o kulüpte değil.")
            continue

        uyelik = 0
        for uyeler in kulupler.values():
            if ogrenci in uyeler:
                uyelik += 1

        if ogrenci in kulupler[kulup]:
            print("Bu öğrenci zaten kayıtlı.")
        elif len(kulupler[kulup]) >= kontenjan[kulup]:
            print(f"{kulup} kulübünün kontenjanı dolu.")
        elif uyelik >= en_fazla:
            print(f"Bir öğrenci en fazla {en_fazla} kulübe girebilir.")
        else:
            kulupler[kulup].add(ogrenci)
            islemler.append((ogrenci, kulup, "kaydoldu"))
            print(f"{ogrenci}, {kulup} kulübüne kaydedildi.")

    elif secim == "4":
        for i, ad in enumerate(adlar, 1):
            print(f"{i} - {ad}")
        bir = input("Birinci kulüp no: ").strip()
        iki = input("İkinci kulüp no: ").strip()

        if bir not in ("1", "2", "3", "4") or iki not in ("1", "2", "3", "4"):
            print("Kulüp numarası 1 ile 4 arasında olmalı.")
            continue
        if bir == iki:
            print("İki farklı kulüp seçmelisin.")
            continue

        ad1 = adlar[int(bir) - 1]
        ad2 = adlar[int(iki) - 1]
        a = kulupler[ad1]
        b = kulupler[ad2]

        sonuclar = [
            ("İkisinde de olan", a & b),
            (f"Sadece {ad1}", a - b),
            (f"Sadece {ad2}", b - a),
            ("Toplam farklı kişi", a | b)
        ]
        print()
        for baslik, kume in sonuclar:
            if len(kume) == 0:
                print(f"{baslik}: yok")
            else:
                print(f"{baslik} ({len(kume)}): {', '.join(sorted(kume))}")

    elif secim == "5":
        aranan = input("Öğrenci adı: ").strip().replace("i", "İ").upper()
        bulunan = []
        for ad, uyeler in kulupler.items():
            if aranan in uyeler:
                bulunan.append(ad)

        if len(bulunan) == 0:
            print("Bu öğrenci hiçbir kulüpte yok.")
        else:
            print(f"{aranan} -> {', '.join(bulunan)}")

    elif secim == "6":
        break

    else:
        print("Geçersiz seçim.")

print()
print("=" * 45)
print("               DÖNEM RAPORU")
print("=" * 45)

herkes = set()
toplam_kayit = 0
for ad, uyeler in kulupler.items():
    herkes = herkes | uyeler
    toplam_kayit += len(uyeler)
    doluluk = len(uyeler) / kontenjan[ad] * 100
    cubuk = "█" * int(doluluk / 10) + "░" * (10 - int(doluluk / 10))
    print(f"{ad:<14} [{cubuk}] %{doluluk:.0f}")

print("-" * 45)
print("Toplam kayıt:", toplam_kayit)
print("Farklı öğrenci:", len(herkes))

if len(islemler) > 0:
    print("Bugünkü işlemler:")
    for ogrenci, kulup, durum in islemler:
        print(f"- {ogrenci}: {kulup} ({durum})")
else:
    print("Bugün işlem yapılmadı.")
