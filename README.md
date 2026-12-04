# Görsel Veri Temsili ve Piksel Sanatı (PPM Formatında Görsel Üretici)

## Öğrenci Bilgileri
- **Ad Soyad:** [sümeyye göncü]
- **Öğrenci Numarası:** [26360859001]
- **Ders:** BLM101 - Bilgisayar Mühendisliğine Giriş (BTÜ)

- ## Proje Konusu
Bu proje, dijital görsellerin pikseller ve RGB (0-255) renk değerleri ile nasıl temsil edildiğini göstermek amacıyla Python ile geliştirilmiş bir **PPM (`P3`) görsel üreticisi**dir. Kullanıcı seçimine göre desen oluşturup bunu metin tabanlı `.ppm` dosyasına yazar.

## Kurulum ve Çalıştırma
1. Bilgisayarınızda **Python 3** ve **Visual Studio Code** (ayrıca VS Code içinde Python eklentisi) kurulu olmalıdır (ek bir kütüphane kurmaya gerek yoktur).
2. GitHub reposundaki **Code > Download ZIP** seçeneği ile proje dosyalarını bilgisayarınıza indirin ve ZIP dosyasını bir klasöre çıkartın.
3. **Visual Studio Code**'u açın, **File > Open Folder** (Klasör Aç) menüsünden çıkarttığınız proje klasörünü seçin.
4. Sol taraftaki dosya gezgininden `kodlar/` (veya `src/`) klasörünün içindeki `.py` dosyasına tıklayın.
5. Kod dosyasını açtıktan sonra sağ üstteki **Run** (üçgen oynat) tuşuna basarak veya `F5` / kısayol ile kodu çalıştırın.
6. Terminal/çıktı ekranındaki yönlendirmelere göre desen seçimi, boyut ve RGB değerlerini girin.
7. Oluşan `.ppm` dosyasını, tarayıcıdaki çevrimiçi bir PPM görüntüleyiciye yükleyerek veya destekleyen bir görüntüleyici ile açarak görseli inceleyebilirsiniz.

## python kodunun çalışma mantığı
Kod öncelikle kullanıcıya üç farklı şekil seçeneği sunar ve bunlara numara verir. İnput kodu ile bu üç şekilden birini seçmesini ister. Burada her bir şekil için ayrı if-elif-else koşulları oluşturur. Kullanıcının seçeceği şekle göre o şekil için ayrılmış koşul ifadesi çalışır. 

Program, kullanıcıdan öncelikle desenin büyüklüklerini ve `rgb` olarak renk değerlerini alır. Daha sonra `ppm` formatında bir dosya oluşturur ve dosyanın içine başlık satrlarını yazar. Bu dosyaya iç içe döngüler ve koşullu ifadelerle satır ve sütunlar üzerinden `pikselleri` gezerek istenen büyüklükte ve renkteki şekli yazdırır. 

Kulanıcı istenenler dışında bir sayı girerse ekranda uyarıyla belirtilir.












 
