def hesap_makinası():
    sayi1 = float(input("Birinci Sayıyı Giriniz: "))
    sayi2 = float(input("İkinci Sayıyı Giriniz: "))

    islem = input("İşlem Seçiniz: (+, -, *, /): ")

    if islem == '+':
        print("Toplama Sonucu:", sayi1 + sayi2)
    elif islem == '-':
        print("Çıkarma Sonucu:", sayi1 - sayi2)
    elif islem == '*':
        print("Çarpma Sonucu:", sayi1 * sayi2)
    elif islem == '/':
        if sayi2 != 0:
            print("Bölme Sonucu:", sayi1 / sayi2)
        else:
            print("Hata: Sıfıra bölünemez!")
    else:
        print("Geçersiz işlem seçtiniz.")

hesap_makinası()
