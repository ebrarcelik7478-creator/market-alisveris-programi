print("🛒 Market Alışveriş Programı")
print("-" * 30)

urunler = []
fiyatlar = []

while True:
    urun = input("Ürün adı (çıkmak için q): ")
    if urun.lower() == "q":
        break

    fiyat = float(input("Fiyatı gir (TL): "))
    urunler.append(urun)
    fiyatlar.append(fiyat)

toplam = sum(fiyatlar)

if toplam >= 100:
    indirim = toplam * 0.10
else:
    indirim = 0

odenecek = toplam - indirim

print("\n🧾 ALIŞVERİŞ FİŞİ")
print("-" * 30)

for i in range(len(urunler)):
    print(f"{urunler[i]} : {fiyatlar[i]} TL")
print("-" * 30)
print("Toplam:", toplam, "TL")
print("İndirim:", indirim, "TL")
print("Ödenecek:", odenecek, "TL")