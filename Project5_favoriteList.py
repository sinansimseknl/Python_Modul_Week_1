ogrenciler = {}

sayi = int(input("Kaç öğrenci gireceksiniz? (en az 3): "))

for _ in range(sayi):
    isim = input("Öğrenci adı: ")
    notlar = []
    for i in range(3):
        not_degeri = float(input(f"{isim} için {i + 1}. notu girin: "))
        notlar.append(not_degeri)
    ogrenciler[isim] = notlar

print("\n- Ortalamalar -")
en_basarili = ""
en_yuksek_ort = -1

for isim, notlar in ogrenciler.items():
    ortalama = sum(notlar) / len(notlar)
    print(f"{isim}: {ortalama:.2f}")
    if ortalama > en_yuksek_ort:
        en_yuksek_ort = ortalama
        en_basarili = isim

print(f"\nEn yüksek ortalama: {en_basarili} ({en_yuksek_ort:.2f})")