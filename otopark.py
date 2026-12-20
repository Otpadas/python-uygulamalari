print("=" * 45)
print("        AVM OTOPARK YÖNETİM SİSTEMİ")
print("=" * 45)

kapasite = 10
yerler = []
girisler = []

for i in range(kapasite):
    yerler.append("")
    girisler.append(0)

cikanlar = []
odemeler = []
kasa = 0

while True:
    print()
    print("1 - Otoparkı göster")
    print("2 - Araç girişi")
    print("3 - Araç çıkışı")
    print("4 - Plaka ara")
    print("5 - Gün sonu ve çıkış")

    secim = input("Seçiminiz: ").strip()

    if secim == "1":
        dolu = 0
        print("-" * 30)
        for i in range(len(yerler)):
            if yerler[i] == "":
                print(f"Yer {i + 1:2}: [ BOŞ ]")
            else:
                print(f"Yer {i + 1:2}: {yerler[i]}  (giriş {girisler[i]}:00)")
                dolu += 1
        print("-" * 30)
        print(f"Dolu: {dolu}  Boş: {kapasite - dolu}")

    elif secim == "2":
        if "" not in yerler:
            print("Otopark tamamen dolu!")
            continue

        plaka = input("Plaka: ").strip().upper().replace(" ", "")

        if len(plaka) < 5 or len(plaka) > 8 or not plaka[:2].isdigit():
            print("Geçersiz plaka.")
            continue

        if plaka in yerler:
            print("Bu araç zaten otoparkta.")
            continue

        saat = input("Giriş saati (8-22): ").strip()
        while not saat.isdigit() or int(saat) < 8 or int(saat) > 22:
            print("Otopark 8 ile 22 arası açıktır.")
            saat = input("Giriş saati (8-22): ").strip()

        print("Boş yerler:", end=" ")
        for i in range(len(yerler)):
            if yerler[i] == "":
                print(i + 1, end=" ")
        print()

        yer = input("Hangi yere park etmek istersiniz? (boş bırakırsanız ilk boş yer) ").strip()

        if yer == "":
            no = yerler.index("")
        elif yer.isdigit() and 1 <= int(yer) <= kapasite and yerler[int(yer) - 1] == "":
            no = int(yer) - 1
        else:
            print("O yer uygun değil, ilk boş yere park edildi.")
            no = yerler.index("")

        yerler[no] = plaka
        girisler[no] = int(saat)
        print(f"{plaka} {no + 1}. yere park etti.")

    elif secim == "3":
        plaka = input("Çıkacak aracın plakası: ").strip().upper().replace(" ", "")

        if plaka not in yerler:
            print("Bu plaka otoparkta yok.")
            continue

        no = yerler.index(plaka)

        cikis = input("Çıkış saati: ").strip()
        while not cikis.isdigit() or int(cikis) < girisler[no] or int(cikis) > 23:
            print(f"Çıkış saati {girisler[no]} ile 23 arası olmalı.")
            cikis = input("Çıkış saati: ").strip()

        sure = int(cikis) - girisler[no]

        if sure <= 1:
            ucret = 0
        elif sure <= 3:
            ucret = 60
        elif sure <= 6:
            ucret = 100
        else:
            ucret = 100 + (sure - 6) * 25

        alisveris = input("AVM'den alışveriş yaptınız mı? (e/h): ").strip().lower()
        if alisveris == "e" and ucret > 0:
            ucret = ucret / 2
            print("Alışveriş indirimi uygulandı.")

        print("-" * 30)
        print("Plaka :", plaka)
        print("Süre  :", sure, "saat")
        print(f"Ücret : {ucret:.2f} TL")
        print("-" * 30)

        kasa += ucret
        cikanlar.append(plaka)
        odemeler.append(ucret)
        yerler[no] = ""
        girisler[no] = 0

    elif secim == "4":
        aranan = input("Plakanın bir kısmını girin: ").strip().upper().replace(" ", "")
        bulundu = False
        for i in range(len(yerler)):
            if aranan != "" and aranan in yerler[i]:
                print(f"{yerler[i]} -> {i + 1}. yerde")
                bulundu = True
        if not bulundu:
            print("Eşleşen araç bulunamadı.")

    elif secim == "5":
        break

    else:
        print("Geçersiz seçim.")

print()
print("=" * 45)
print("              GÜN SONU RAPORU")
print("=" * 45)
print("Çıkış yapan araç sayısı:", len(cikanlar))
print(f"Toplam kasa: {kasa:.2f} TL")

if len(odemeler) > 0:
    print(f"Ortalama ödeme: {sum(odemeler) / len(odemeler):.2f} TL")
    en_cok = max(odemeler)
    print(f"En yüksek ödeme: {en_cok:.2f} TL ({cikanlar[odemeler.index(en_cok)]})")
    print("Ücretsiz çıkan araç sayısı:", odemeler.count(0))

kalanlar = []
for p in yerler:
    if p != "":
        kalanlar.append(p)

if len(kalanlar) > 0:
    print("Gece otoparkta kalan araçlar:", ", ".join(kalanlar))
else:
    print("Otopark boş kapandı.")
