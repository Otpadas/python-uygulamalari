print("*" * 40)
print("            YILDIZ ATÖLYESİ")
print("*" * 40)

sekiller = ("Kare", "İçi boş kare", "Artan üçgen", "Ters üçgen", "Piramit", "Baklava")

karakter = "*"
cizilenler = []

while True:
    print()
    for i, ad in enumerate(sekiller, 1):
        print(f"{i} - {ad}")
    print("7 - Karakteri değiştir (şu an:", karakter + ")")
    print("8 - Çizdiklerimi göster")
    print("9 - Çıkış")

    secim = input("Seçiminiz: ").strip()

    if secim == "9":
        break

    if secim == "7":
        yeni = input("Yeni karakter: ").strip()
        if len(yeni) == 1:
            karakter = yeni
            print("Artık şununla çiziyoruz:", karakter)
        else:
            print("Tek bir karakter girmelisin.")
        continue

    if secim == "8":
        if len(cizilenler) == 0:
            print("Henüz bir şey çizmedin.")
        for ad, boy, adet in cizilenler:
            print(f"{ad} (n = {boy}) -> {adet} karakter")
        continue

    if secim not in ("1", "2", "3", "4", "5", "6"):
        print("Geçersiz seçim.")
        continue

    boy = input("Boyut n (2-15): ").strip()
    while not boy.isdigit() or int(boy) < 2 or int(boy) > 15:
        print("2 ile 15 arasında bir sayı gir.")
        boy = input("Boyut n (2-15): ").strip()
    n = int(boy)

    sayac = 0
    print()

    if secim == "1":
        for i in range(n):
            for j in range(n):
                print(karakter, end=" ")
                sayac += 1
            print()

    elif secim == "2":
        for i in range(n):
            for j in range(n):
                if i == 0 or i == n - 1 or j == 0 or j == n - 1:
                    print(karakter, end=" ")
                    sayac += 1
                else:
                    print(" ", end=" ")
            print()

    elif secim == "3":
        for i in range(1, n + 1):
            for j in range(i):
                print(karakter, end=" ")
                sayac += 1
            print()

    elif secim == "4":
        for i in range(n, 0, -1):
            for j in range(i):
                print(karakter, end=" ")
                sayac += 1
            print()

    elif secim == "5":
        for i in range(1, n + 1):
            for b in range(n - i):
                print(" ", end="")
            for j in range(i):
                print(karakter, end=" ")
                sayac += 1
            print()

    else:
        for i in range(1, n + 1):
            for b in range(n - i):
                print(" ", end="")
            for j in range(i):
                print(karakter, end=" ")
                sayac += 1
            print()
        for i in range(n - 1, 0, -1):
            for b in range(n - i):
                print(" ", end="")
            for j in range(i):
                print(karakter, end=" ")
                sayac += 1
            print()

    ad = sekiller[int(secim) - 1]
    print()
    print(f"{ad} çizildi, {sayac} tane {karakter} kullanıldı.")
    cizilenler.append((ad, n, sayac))

print()
print("=" * 40)
print("              ATÖLYE ÖZETİ")
print("=" * 40)

if len(cizilenler) == 0:
    print("Bugün hiç çizim yapılmadı.")
else:
    toplam = 0
    farkli = set()
    en_buyuk = cizilenler[0]

    for cizim in cizilenler:
        toplam += cizim[2]
        farkli.add(cizim[0])
        if cizim[2] > en_buyuk[2]:
            en_buyuk = cizim

    print("Çizim sayısı:", len(cizilenler))
    print("Farklı şekil:", len(farkli), "/", len(sekiller))
    print("Kullanılan toplam karakter:", toplam)
    print(f"En kalabalık çizim: {en_buyuk[0]} (n = {en_buyuk[1]}, {en_buyuk[2]} karakter)")

    if len(farkli) == len(sekiller):
        print("Bütün şekilleri çizdin, finale hazırsın!")
