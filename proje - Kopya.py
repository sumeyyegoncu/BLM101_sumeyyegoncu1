print("bir sekil secin")
print("1 - satranc tahtasi")
print("2 - uc renkli bayrak")
print("3 - arti (+) isareti")

secim = int(input("sekil numarasi (1, 2 ya da 3): "))

if secim == 1:
    #1. ŞEKİL (SATRANÇ TAHTASI ŞEKLİ)
    #önce kullanıcıdan şeklin boyutlarını alalım
    karesayisi = int(input("bir satirdaki kare sayisi: "))
    kareboyutu = int(input("her bir karenin boyutu: "))
    #kullanıcıdan şekil için iki tane renk alalım
    #1. renk:
    print("1. rengi girin (0-255 arasi):")
    r1 = int(input("R1:"))
    g1 = int(input("G1:"))
    b1 = int(input("B1:"))
    #2. renk:
    print("2. rengi girin (0-255 arasi):")
    r2 = int(input("R2:"))
    g2 = int(input("G2:"))
    b2 = int(input("B2:"))

    genislik = karesayisi*kareboyutu
    yukseklik = karesayisi*kareboyutu
    dosya_adi = "satranctahtasi.ppm"
    #dosyayı oluşturalım
    with open(dosya_adi, "w") as f:
        f.write("P3\n") #dosyanın ppm formatında olduğunu belirtir
        f.write(f"{genislik} {yukseklik}\n") #dosyanın piksel boyutunu belirtir
        f.write("255\n") #maxval değerini belirtir

        for y in range(yukseklik): #satır numarasını belirler
            kare_y = y // kareboyutu #mevcut satırın kaçıncı karesinde olduğunu belirler
            for x in range(genislik): #sütun numarasını belirler
                kare_x = x // kareboyutu #mevcut sütunun kaçıncı karesinde olduğunu belirler
                if (kare_x + kare_y) % 2 == 0: 
                    f.write(f"{r1} {g1} {b1} ")
                else:
                    f.write(f"{r2} {g2} {b2} ")
            #iç döngü her kırıldığında satır biter. bu yüzden alt satıra geçmeliyiz. 
            f.write("\n")

    print(f"'{dosya_adi}' basariyla olusturuldu!")

elif secim == 2:
    #2. şekil (üç renkli bayrak şekli)
    #kullanıcıdan şeklin yüksekliğini alalım
    yukseklik = int(input("bayragin kisa kenari (yuksekligi):"))
    #şeklin genişliği, yüksekliğinin 1,5 katı olacak şekilde düzenleyelim
    genislik = int(yukseklik * 1.5)
    #her şerit için bir renk belirlenecek (üç şerit=üç renk)
    serityuksekligi = yukseklik // 3
    #kullanıcıdan renkleri alalım
    print("1. (ust) seridin rengi (0-255 arasi):")
    r1 = int(input("R1:"))
    g1 = int(input("G1:"))
    b1 = int(input("B1:"))

    print("2. (orta) seridin rengi (0-255 arasi):")
    r2 = int(input("R2:"))
    g2 = int(input("G2:"))
    b2 = int(input("B2:"))

    print("3. (alt) seridin rengi (0-255 arasi):")
    r3 = int(input("R3:"))
    g3 = int(input("G3:"))
    b3 = int(input("B3:"))

    dosya_adi = "ucrenklibayrak.ppm"

    with open(dosya_adi, "w") as f:
        f.write("P3\n")
        f.write(f"{genislik} {yukseklik}\n")
        f.write("255\n")
        #yazılacak pikselin kaçıncı şeritte olacağını belirlemek için for döngüsü,
        #bu pikselin şerit numarasına göre hangi renkte olacağını belirlemek için koşullu ifade kullanalım.
        for y in range(yukseklik): #bu döngü satırları dolaşır. her satırda kaçıncı şeritte olduğumuz tekrar tekrar kontrol edilir.
            if y < serityuksekligi:
                r, g, b = r1, g1, b1
            elif serityuksekligi <= y < 2 * serityuksekligi:
                r, g, b = r2, g2, b2
            else:
                r, g, b = r3, g3, b3

            for x in range(genislik): #bu döngü sütunları dolaşır
                f.write(f"{r} {g} {b} ")
            f.write("\n")

    print(f"'{dosya_adi}' ({genislik}x{yukseklik}) basariyla olusturuldu!")

elif secim == 3:
    # 3. SEKIL: ARTI (+) ISARETI
    boyut = int(input("Gorsel boyutu (kare olsun, ornek 200): "))
    kalinlik = int(input("Arti isaretinin kalinligi (piksel, ornek 40): "))

    print("Arka plan rengi (0-255 arasi):")
    arka_r = int(input("  R: "))
    arka_g = int(input("  G: "))
    arka_b = int(input("  B: "))

    print("Arti (+) isaretinin rengi (0-255 arasi):")
    arti_r = int(input("  R: "))
    arti_g = int(input("  G: "))
    arti_b = int(input("  B: "))

    baslangic = (boyut - kalinlik) // 2
    bitis = baslangic + kalinlik
    dosya_adi = "arti_isareti.ppm"

    with open(dosya_adi, "w") as f:
        f.write("P3\n")
        f.write(f"{boyut} {boyut}\n")
        f.write("255\n")

        for y in range(boyut):
            for x in range(boyut):
                yatay_cubukta = (baslangic <= y < bitis)
                dikey_cubukta = (baslangic <= x < bitis)

                if yatay_cubukta or dikey_cubukta:
                    f.write(f"{arti_r} {arti_g} {arti_b} ")
                else:
                    f.write(f"{arka_r} {arka_g} {arka_b} ")
            f.write("\n")

    print(f"'{dosya_adi}' ({boyut}x{boyut}) basariyla olusturuldu!")

else:
    print("Gecersiz secim! Lutfen 1, 2 veya 3 giriniz.")
