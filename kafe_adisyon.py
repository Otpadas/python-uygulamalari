print("=" * 45)
print("            KAFE ADİSYON SİSTEMİ")
print("=" * 45)

menu = {
    "Çay": 25,
    "Türk Kahvesi": 70,
    "Latte": 110,
    "Limonata": 85,
    "Tost": 120,
    "Cheesecake": 160,
    "Su": 15
}
urunler = list(menu.keys())

masa_sayisi = 5
masalar = {}
for no in range(1, masa_sayisi + 1):
    masalar[no] = {}

satilanlar = {}
hesaplar = []

while True:
    print()
    print("1 - Menüyü göster")
    print("2 - Masaları göster")
    print("3 - Sipariş ekle")
    print("4 - Sipariş sil")
    print("5 - Hesap kes")
    print("6 - Gün sonu ve çıkış")

    secim = input("Seçiminiz: ").strip()

    if secim == "1":
        print("-" * 30)
        for i, urun in enumerate(urunler, 1):
            print(f"{i} - {urun:<15} {menu[urun]:>5} TL")
        print("-" * 30)

    elif secim == "2":
        for no, siparis in masalar.items():
            if len(siparis) == 0:
                print(f"Masa {no}: boş")
            else:
                tutar = 0
                for urun, adet in siparis.items():
                    tutar += menu[urun] * adet
                print(f"Masa {no}: {sum(siparis.values())} ürün, {tutar} TL")

    elif secim == "3" or secim == "4" or secim == "5":
        masa = input(f"Masa no (1-{masa_sayisi}): ").strip()
        if not masa.isdigit() or int(masa) not in masalar:
            print("Böyle bir masa yok.")
            continue

        masa = int(masa)
        siparis = masalar[masa]

        if secim != "3" and len(siparis) == 0:
            print("Bu masada sipariş yok.")
            continue

        if secim == "3":
            for i, urun in enumerate(urunler, 1):
                print(f"{i}) {urun}", end="  ")
            print()

            sira = input("Ürün no: ").strip()
            if not sira.isdigit() or int(sira) < 1 or int(sira) > len(urunler):
                print("Menüde böyle bir ürün yok.")
                continue

            adet = input("Kaç adet? ").strip()
            if not adet.isdigit() or int(adet) < 1:
                print("Adet en az 1 olmalı.")
                continue

            urun = urunler[int(sira) - 1]
            siparis[urun] = siparis.get(urun, 0) + int(adet)
            print(f"Masa {masa}: {adet} x {urun} eklendi.")

        elif secim == "4":
            liste = list(siparis.keys())
            for i, urun in enumerate(liste, 1):
                print(f"{i} - {urun} x{siparis[urun]}")

            sira = input("Hangisinden 1 adet silinsin? ").strip()
            if not sira.isdigit() or int(sira) < 1 or int(sira) > len(liste):
                print("Geçersiz seçim.")
                continue

            urun = liste[int(sira) - 1]
            siparis[urun] -= 1
            if siparis[urun] == 0:
                siparis.pop(urun)
            print(f"1 adet {urun} silindi.")

        else:
            print()
            print("-" * 35)
            print(f"MASA {masa} ADİSYONU")
            print("-" * 35)
            toplam = 0
            for urun, adet in siparis.items():
                tutar = menu[urun] * adet
                toplam += tutar
                satilanlar[urun] = satilanlar.get(urun, 0) + adet
                print(f"{urun:<15} x{adet:<3} {tutar:>8} TL")
            print("-" * 35)

            ogrenci = input("Öğrenci indirimi var mı? (e/h): ").strip().lower()
            if ogrenci == "e":
                indirim = toplam * 0.10
                toplam -= indirim
                print(f"Öğrenci indirimi: -{indirim:.2f} TL")

            print(f"Ödenecek: {toplam:.2f} TL")

            kisi = input("Hesap kaça bölünsün? (boş = 1): ").strip()
            if kisi.isdigit() and int(kisi) > 1:
                print(f"Kişi başı: {toplam / int(kisi):.2f} TL")

            hesaplar.append((masa, toplam))
            masalar[masa] = {}
            print("Hesap kapandı, masa boşaldı.")

    elif secim == "6":
        acik = []
        for no, siparis in masalar.items():
            if len(siparis) > 0:
                acik.append(str(no))

        if len(acik) > 0:
            print("Hesabı kesilmeyen masalar var:", ", ".join(acik))
            emin = input("Yine de çıkılsın mı? (e/h): ").strip().lower()
            if emin != "e":
                continue
        break

    else:
        print("Geçersiz seçim.")

print()
print("=" * 45)
print("              GÜN SONU RAPORU")
print("=" * 45)

if len(hesaplar) == 0:
    print("Bugün hiç hesap kesilmedi.")
else:
    ciro = 0
    for masa, tutar in hesaplar:
        print(f"Masa {masa}: {tutar:.2f} TL")
        ciro += tutar

    print("-" * 45)
    print("Kesilen hesap sayısı:", len(hesaplar))
    print(f"Toplam ciro: {ciro:.2f} TL")
    print(f"Ortalama hesap: {ciro / len(hesaplar):.2f} TL")

    en_cok = max(satilanlar.values())
    print("En çok satan:", end=" ")
    for urun, adet in satilanlar.items():
        if adet == en_cok:
            print(f"{urun} ({adet} adet)", end="  ")
    print()

    hic = set(urunler) - set(satilanlar.keys())
    if len(hic) > 0:
        print("Hiç satılmayanlar:", ", ".join(sorted(hic)))
