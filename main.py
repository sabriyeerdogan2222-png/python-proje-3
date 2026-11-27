print("===================================")
print(" 3 BOYUTLU GEOMETRİK CİSİMLER")
print("===================================")

print("1 - Küp")
print("2 - Dikdörtgenler Prizması")
print("3 - Küre")
print("4 - Silindir")
print("5 - Koni")
print("6 - Çıkış")

secim = input("Seçiminizi giriniz: ")

if secim == "1":
    print("Küp seçildi.")

    ayrit = float(input("Küpün ayrıtını giriniz: "))

    yuzey_alani = 6 * ayrit * ayrit
    hacim = ayrit * ayrit * ayrit

    print("Yüzey Alanı:", yuzey_alani)
    print("Hacim:", hacim)

if secim == "2":
    print("Dikdörtgenler Prizması seçildi.")

    uzunluk = float(input("Uzunluğu giriniz: "))
    genislik = float(input("Genişliği giriniz: "))
    yukseklik = float(input("Yüksekliği giriniz: "))

    yuzey_alani = 2 * (uzunluk * genislik + uzunluk * yukseklik + genislik * yukseklik)

    hacim = uzunluk * genislik * yukseklik

    print("Yüzey Alanı:", yuzey_alani)
    print("Hacim:", hacim)