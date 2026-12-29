
print("=== AKILLI GÜVENLİK KAPISI ===")

rol = input("Rolünüzü giriniz: ").strip().lower()

if rol == "yönetici":
    print("Erişim izni verildi.")
    print("Hoş Geldiniz Sayın Yönetici.")

elif rol == "personel":
    try:
        derece = int(input("Güvenlik derecenizi giriniz: "))

        if derece >= 3:
            print("Erişim izni verildi. Laboratuvar alanına geçebilirsiniz.")
        else:
            print("Erişim engellendi. Yetersiz güvenlik derecesi!")

    except ValueError:
        print("Hatalı giriş! Güvenlik protokolü devreye girdi.")

else:
    print("Hatalı rol tanımlaması! Güvenlik protokolü devreye girdi.")
