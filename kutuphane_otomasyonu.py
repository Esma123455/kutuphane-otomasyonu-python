# Kütüphane Yönetim Sistemi (Dosya Tabanlı Konsol Uygulaması)

KULLANICILAR = "kullanicilar.txt"  # Kullanıcı bilgilerinin saklandığı dosya
KITAPLAR = "kitaplar.txt"          # Kitap bilgilerinin saklandığı dosya


def dosya_yap():
    """Veri dosyaları mevcut değilse başlangıçta oluşturur."""
    for dosya_adi in (KULLANICILAR, KITAPLAR):
        try:
            with open(dosya_adi, 'x', encoding='utf-8'):
                pass
        except FileExistsError:
            pass


def kullanicilari_al():
    """Kullanıcıları dosyadan okur ve yapılandırılmış liste döndürür."""
    kullanicilar = [0] * 100
    sayac = 0
    try:
        with open(KULLANICILAR, 'r', encoding='utf-8') as dosya:
            satirlar = dosya.read()

        satir = ""
        i = 0
        while i < len(satirlar):
            if satirlar[i] == '\n' and satir:
                parca = [""] * 4  # No, ad, soyad, ödünç kitaplar
                p = 0
                for j in range(len(satir)):
                    if satir[j] == ',':
                        p += 1
                    elif p < 4:
                        parca[p] += satir[j]

                odunc = [""] * 10
                odunc_sayac = 0
                odunc_satir = ""
                for k in range(len(parca[3])):
                    if parca[3][k] == ';':
                        if odunc_satir and odunc_sayac < 10:
                            odunc[odunc_sayac] = odunc_satir
                            odunc_sayac += 1
                        odunc_satir = ""
                    else:
                        odunc_satir += parca[3][k]
                if odunc_satir and odunc_sayac < 10:
                    odunc[odunc_sayac] = odunc_satir
                    odunc_sayac += 1

                kullanicilar[sayac] = {
                    "no": parca[0],
                    "ad": parca[1],
                    "soyad": parca[2],
                    "odunc": odunc,
                    "odunc_sayac": odunc_sayac
                }
                sayac += 1
                satir = ""
            else:
                satir += satirlar[i]
            i += 1
        return kullanicilar, sayac
    except Exception:
        print("Kullanıcı dosyası okunamadı!")
        return kullanicilar, 0


def kitaplari_al():
    """Kitapları dosyadan okur ve yapılandırılmış liste döndürür."""
    kitaplar = [0] * 100
    sayac = 0
    try:
        with open(KITAPLAR, 'r', encoding='utf-8') as dosya:
            satirlar = dosya.read()

        satir = ""
        i = 0
        while i < len(satirlar):
            if satirlar[i] == '\n' and satir:
                parca = [""] * 5  # No, başlık, yazar, durum, alan
                p = 0
                for j in range(len(satir)):
                    if satir[j] == ',':
                        p += 1
                    elif p < 5:
                        parca[p] += satir[j]

                kitaplar[sayac] = {
                    "no": parca[0],
                    "baslik": parca[1],
                    "yazar": parca[2],
                    "durum": parca[3],
                    "alan": parca[4]
                }
                sayac += 1
                satir = ""
            else:
                satir += satirlar[i]
            i += 1
        return kitaplar, sayac
    except Exception:
        print("Kitap dosyası okunamadı!")
        return kitaplar, 0


def kullanicilari_yaz(kullanicilar, sayac):
    """Kullanıcı listesini dosyaya kaydeder."""
    try:
        with open(KULLANICILAR, 'w', encoding='utf-8') as dosya:
            for i in range(sayac):
                odunc = ""
                for j in range(kullanicilar[i]["odunc_sayac"]):
                    odunc += kullanicilar[i]["odunc"][j]
                    if j < kullanicilar[i]["odunc_sayac"] - 1:
                        odunc += ";"
                dosya.write(f"{kullanicilar[i]['no']},{kullanicilar[i]['ad']},{kullanicilar[i]['soyad']},{odunc}\n")
    except Exception:
        print("Kullanıcı kaydetme hatası!")


def kitaplari_yaz(kitaplar, sayac):
    """Kitap listesini dosyaya kaydeder."""
    try:
        with open(KITAPLAR, 'w', encoding='utf-8') as dosya:
            for i in range(sayac):
                dosya.write(
                    f"{kitaplar[i]['no']},{kitaplar[i]['baslik']},{kitaplar[i]['yazar']},"
                    f"{kitaplar[i]['durum']},{kitaplar[i]['alan']}\n"
                )
    except Exception:
        print("Kitap kaydetme hatası!")


def kontrol(no, kitap_no):
    """Kullanıcı ve kitap numaralarının kayıtlı olup olmadığını kontrol eder."""
    kullanicilar, k_sayac = kullanicilari_al()
    kitaplar, ktp_sayac = kitaplari_al()
    sonuc = {"kullanici": 0, "kitap": 0}
    if no:
        for i in range(k_sayac):
            if kullanicilar[i]["no"] == no:
                sonuc["kullanici"] = 1
                break
    if kitap_no:
        for i in range(ktp_sayac):
            if kitaplar[i]["no"] == kitap_no:
                sonuc["kitap"] = 1
                break
    return sonuc


def kullanici_ek(no, ad, soyad):
    kullanicilar, sayac = kullanicilari_al()
    if sayac >= 100:
        print("Maksimum kullanıcı kapasitesine (100) ulaşıldı!")
        return
    if kontrol(no, "")["kullanici"]:
        print("Bu numara zaten kayıtlı!")
        return
    if not (no and ad and soyad):
        print("Boş bilgi girilemez!")
        return
    if "," in no or "," in ad or "," in soyad:
        print("Bilgilerde virgül (,) kullanılamaz!")
        return

    kullanicilar[sayac] = {"no": no, "ad": ad, "soyad": soyad, "odunc": [""] * 10, "odunc_sayac": 0}
    sayac += 1
    kullanicilari_yaz(kullanicilar, sayac)
    print(f"{ad} {soyad} sisteme eklendi.")


def kullanici_sil(no):
    kullanicilar, sayac = kullanicilari_al()
    if not kontrol(no, "")["kullanici"]:
        print("Kullanıcı bulunamadı!")
        return
    for i in range(sayac):
        if kullanicilar[i]["no"] == no:
            if kullanicilar[i]["odunc_sayac"] > 0:
                print("Kullanıcının üzerinde ödünç kitap var, silinemez!")
                return
            for j in range(i, sayac - 1):
                kullanicilar[j] = kullanicilar[j + 1]
            sayac -= 1
            kullanicilari_yaz(kullanicilar, sayac)
            print("Kullanıcı silindi.")
            return


def kullanici_guncel(no, yeni_ad, yeni_soyad):
    kullanicilar, sayac = kullanicilari_al()
    if not kontrol(no, "")["kullanici"]:
        print("Kullanıcı bulunamadı!")
        return
    if "," in yeni_ad or "," in yeni_soyad:
        print("Bilgilerde virgül (,) kullanılamaz!")
        return
    for i in range(sayac):
        if kullanicilar[i]["no"] == no:
            if yeni_ad:
                kullanicilar[i]["ad"] = yeni_ad
            if yeni_soyad:
                kullanicilar[i]["soyad"] = yeni_soyad
            kullanicilari_yaz(kullanicilar, sayac)
            print("Kullanıcı güncellendi.")
            return


def kullanici_bul(no):
    kullanicilar, sayac = kullanicilari_al()
    if not kontrol(no, "")["kullanici"]:
        print("Kullanıcı bulunamadı!")
        return
    for i in range(sayac):
        if kullanicilar[i]["no"] == no:
            odunc = "; ".join(kullanicilar[i]["odunc"][:kullanicilar[i]["odunc_sayac"]]) or "Yok"
            print(f"No: {kullanicilar[i]['no']} | Ad Soyad: {kullanicilar[i]['ad']} {kullanicilar[i]['soyad']} | Ödünç Kitaplar: {odunc}")
            return


def kullanicilari_listele():
    """Sistemdeki tüm kullanıcıları tablo formatında listeler."""
    kullanicilar, sayac = kullanicilari_al()
    if sayac == 0:
        print("Sistemde kayıtlı kullanıcı bulunmamaktadır.")
        return
    print("\n--- KAYITLI KULLANICILAR ---")
    print(f"{'No':<10} {'Ad Soyad':<25} {'Ödünç Kitaplar'}")
    print("-" * 55)
    for i in range(sayac):
        ad_soyad = f"{kullanicilar[i]['ad']} {kullanicilar[i]['soyad']}"
        odunc = "; ".join(kullanicilar[i]["odunc"][:kullanicilar[i]["odunc_sayac"]]) or "Yok"
        print(f"{kullanicilar[i]['no']:<10} {ad_soyad:<25} {odunc}")


def kitap_ek(no, baslik, yazar):
    kitaplar, sayac = kitaplari_al()
    if sayac >= 100:
        print("Maksimum kitap kapasitesine (100) ulaşıldı!")
        return
    if kontrol("", no)["kitap"]:
        print("Bu kitap numarası zaten kayıtlı!")
        return
    if not (no and baslik and yazar):
        print("Boş bilgi girilemez!")
        return
    if "," in no or "," in baslik or "," in yazar:
        print("Bilgilerde virgül (,) kullanılamaz!")
        return

    kitaplar[sayac] = {"no": no, "baslik": baslik, "yazar": yazar, "durum": "mevcut", "alan": "Yok"}
    sayac += 1
    kitaplari_yaz(kitaplar, sayac)
    print(f"'{baslik}' kitabı eklendi.")


def kitap_sil(no):
    kitaplar, sayac = kitaplari_al()
    if not kontrol("", no)["kitap"]:
        print("Kitap bulunamadı!")
        return
    for i in range(sayac):
        if kitaplar[i]["no"] == no:
            if kitaplar[i]["durum"] == "odunc":
                print("Kitap şu an ödünçte olduğu için silinemez!")
                return
            for j in range(i, sayac - 1):
                kitaplar[j] = kitaplar[j + 1]
            sayac -= 1
            kitaplari_yaz(kitaplar, sayac)
            print("Kitap silindi.")
            return


def kitap_guncel(no, yeni_baslik, yeni_yazar):
    kitaplar, sayac = kitaplari_al()
    if not kontrol("", no)["kitap"]:
        print("Kitap bulunamadı!")
        return
    if "," in yeni_baslik or "," in yeni_yazar:
        print("Bilgilerde virgül (,) kullanılamaz!")
        return
    for i in range(sayac):
        if kitaplar[i]["no"] == no:
            if yeni_baslik:
                kitaplar[i]["baslik"] = yeni_baslik
            if yeni_yazar:
                kitaplar[i]["yazar"] = yeni_yazar
            kitaplari_yaz(kitaplar, sayac)
            print("Kitap güncellendi.")
            return


def kitap_bul(no):
    kitaplar, sayac = kitaplari_al()
    if not kontrol("", no)["kitap"]:
        print("Kitap bulunamadı!")
        return
    for i in range(sayac):
        if kitaplar[i]["no"] == no:
            print(f"No: {kitaplar[i]['no']} | Başlık: {kitaplar[i]['baslik']} | Yazar: {kitaplar[i]['yazar']} | Durum: {kitaplar[i]['durum']}")
            return


def kitaplari_listele():
    """Sistemdeki tüm kitapları tablo formatında listeler."""
    kitaplar, sayac = kitaplari_al()
    if sayac == 0:
        print("Sistemde kayıtlı kitap bulunmamaktadır.")
        return
    print("\n--- KAYITLI KİTAPLAR ---")
    print(f"{'No':<8} {'Başlık':<25} {'Yazar':<20} {'Durum':<10} {'Alan Üye'}")
    print("-" * 75)
    for i in range(sayac):
        print(
            f"{kitaplar[i]['no']:<8} {kitaplar[i]['baslik']:<25} "
            f"{kitaplar[i]['yazar']:<20} {kitaplar[i]['durum']:<10} {kitaplar[i]['alan']}"
        )


def kitap_ver(kitap_no, kullanici_no):
    kullanicilar, k_sayac = kullanicilari_al()
    kitaplar, ktp_sayac = kitaplari_al()
    if not kontrol(kullanici_no, kitap_no)["kullanici"]:
        print("Kullanıcı bulunamadı!")
        return
    if not kontrol(kullanici_no, kitap_no)["kitap"]:
        print("Kitap bulunamadı!")
        return

    for i in range(ktp_sayac):
        if kitaplar[i]["no"] == kitap_no:
            if kitaplar[i]["durum"] == "odunc":
                print("Bu kitap zaten ödünç verilmiş!")
                return
            for j in range(k_sayac):
                if kullanicilar[j]["no"] == kullanici_no:
                    if kullanicilar[j]["odunc_sayac"] >= 10:
                        print("Bu kullanıcı maksimum ödünç kitap sınırına (10) ulaşmış!")
                        return
                    kitaplar[i]["durum"] = "odunc"
                    kitaplar[i]["alan"] = kullanici_no
                    kullanicilar[j]["odunc"][kullanicilar[j]["odunc_sayac"]] = kitap_no
                    kullanicilar[j]["odunc_sayac"] += 1
                    kullanicilari_yaz(kullanicilar, k_sayac)
                    kitaplari_yaz(kitaplar, ktp_sayac)
                    print("Kitap ödünç verildi.")
                    return


def kitap_al(kitap_no):
    kitaplar, ktp_sayac = kitaplari_al()
    kullanicilar, k_sayac = kullanicilari_al()
    if not kontrol("", kitap_no)["kitap"]:
        print("Kitap bulunamadı!")
        return

    for i in range(ktp_sayac):
        if kitaplar[i]["no"] == kitap_no:
            if kitaplar[i]["durum"] == "mevcut":
                print("Kitap zaten kütüphanede mevcut!")
                return
            kullanici_no = kitaplar[i]["alan"]
            kitaplar[i]["durum"] = "mevcut"
            kitaplar[i]["alan"] = "Yok"
            for j in range(k_sayac):
                if kullanicilar[j]["no"] == kullanici_no:
                    for k in range(kullanicilar[j]["odunc_sayac"]):
                        if kullanicilar[j]["odunc"][k] == kitap_no:
                            for l in range(k, kullanicilar[j]["odunc_sayac"] - 1):
                                kullanicilar[j]["odunc"][l] = kullanicilar[j]["odunc"][l + 1]
                            kullanicilar[j]["odunc_sayac"] -= 1
                            kullanicilari_yaz(kullanicilar, k_sayac)
                            kitaplari_yaz(kitaplar, ktp_sayac)
                            print("Kitap iade alındı.")
                            return
                    print("Kitap kaydı kullanıcıda bulunamadı!")
                    return


def program():
    dosya_yap()
    while True:
        print("\n=== KÜTÜPHANE YÖNETİM SİSTEMİ ===")
        print("1. Kullanıcı Ekle")
        print("2. Kullanıcı Sil")
        print("3. Kullanıcı Güncelle")
        print("4. Kullanıcı Ara")
        print("5. Tüm Kullanıcıları Listele")
        print("6. Kitap Ekle")
        print("7. Kitap Sil")
        print("8. Kitap Güncelle")
        print("9. Kitap Ara")
        print("10. Tüm Kitapları Listele")
        print("11. Kitap Ödünç Ver")
        print("12. Kitap İade Al")
        print("13. Çıkış")
        secim = input("Seçiminiz (1-13): ").strip()

        if not secim.isdigit():
            print("Lütfen geçerli bir sayı girin!")
            continue

        secim = int(secim)
        if secim == 1:
            no = input("Kullanıcı No: ").strip()
            ad = input("Ad: ").strip()
            soyad = input("Soyad: ").strip()
            kullanici_ek(no, ad, soyad)
        elif secim == 2:
            no = input("Silinecek Kullanıcı No: ").strip()
            kullanici_sil(no)
        elif secim == 3:
            no = input("Güncellenecek Kullanıcı No: ").strip()
            yeni_ad = input("Yeni Ad (Değiştirmemek için boş bırakın): ").strip()
            yeni_soyad = input("Yeni Soyad (Değiştirmemek için boş bırakın): ").strip()
            kullanici_guncel(no, yeni_ad, yeni_soyad)
        elif secim == 4:
            no = input("Aranacak Kullanıcı No: ").strip()
            kullanici_bul(no)
        elif secim == 5:
            kullanicilari_listele()
        elif secim == 6:
            no = input("Kitap No: ").strip()
            baslik = input("Kitap Başlığı: ").strip()
            yazar = input("Yazar: ").strip()
            kitap_ek(no, baslik, yazar)
        elif secim == 7:
            no = input("Silinecek Kitap No: ").strip()
            kitap_sil(no)
        elif secim == 8:
            no = input("Güncellenecek Kitap No: ").strip()
            yeni_baslik = input("Yeni Başlık (Değiştirmemek için boş bırakın): ").strip()
            yeni_yazar = input("Yeni Yazar (Değiştirmemek için boş bırakın): ").strip()
            kitap_guncel(no, yeni_baslik, yeni_yazar)
        elif secim == 9:
            no = input("Aranacak Kitap No: ").strip()
            kitap_bul(no)
        elif secim == 10:
            kitaplari_listele()
        elif secim == 11:
            kitap_no = input("Ödünç Verilecek Kitap No: ").strip()
            kullanici_no = input("Alan Kullanıcı No: ").strip()
            kitap_ver(kitap_no, kullanici_no)
        elif secim == 12:
            kitap_no = input("İade Alınacak Kitap No: ").strip()
            kitap_al(kitap_no)
        elif secim == 13:
            print("Sistemden çıkılıyor. Güle güle!")
            break
        else:
            print("Lütfen 1-13 arası bir değer girin!")


if __name__ == "__main__":
    program()