
print("=== KOD-ASİSTAN AKTİF ÇALIŞMA ORTAMI BAŞLATILDI ===")

while True:
    print("\n--- ANA MENÜ ---")
    print("1 - Sepet ve İndirim Hesaplama")
    print("2 - Sistem Durum Raporunu Görüntüle")
    print("3 - Güvenli Çıkış")
    print("----------------")

    secim = input("İşlem numarasını giriniz (1/2/3): ").strip()

    # Hatalı menü girişlerini kontrol et
    if secim != "1" and secim != "2" and secim != "3":
        print("Hatalı Seçim! Lütfen 1, 2 veya 3 giriniz.")
        continue

    if secim == "1":
        print("\n[MODÜL TETİKLENDİ: Sepet Hesaplama]")

        try:
            tutar = float(input("Sepet tutarını giriniz (TL): "))

            if tutar < 0:
                print("Tutar negatif olamaz.")
            elif tutar > 500:
                print(f"%10 İndirim Uygulandı! Ödenecek Tutar: {tutar * 0.90:.2f} TL")
            else:
                print(f"Net Ödenecek Tutar: {tutar:.2f} TL")

        except ValueError:
            print("Lütfen geçerli bir sayısal tutar giriniz.")

    elif secim == "2":
        print("\n[MODÜL TETİKLENDİ: Örnek Sistem Durumu Raporu]")
        print("Mevcut Sürüm: Kod-Asistan v0.3")
        print("Bellek Durumu: RAM Kararlı | Çekirdek Motor: Aktif")
        print("Depo Entegrasyonu: Bulut Deposu Bağlantısı Hazır.")

    elif secim == "3":
        print("\nGüvenli çıkış protokolü devreye girdi.")
        print("Güvenli günler dileriz!")
        break

print("\n=== PROGRAM BAŞARIYLA KAPATILDI ===")
