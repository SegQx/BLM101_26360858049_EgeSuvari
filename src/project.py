#Fonksiyonlar arasında paylaşılan değişkenler ve sabitler.
deger = ""
metin = ""
key = ""
sonuc_metin = ""
ascii_sinir = 127
harf_sayisi = 26

#Giriş ekranını bize tanımlar ve yapmak istediğimiz işlemi seçen 'deger'e atama yapmamızı sağlar.
def giris_menusu():
    global deger
    print("\n***********************************************\n\nASCII Çevirme ve Sezar Şifreleme/Çözme Programı\n\n***********************************************\n")
    print("Gerçekleştirmek istediğiniz işlemi seçin:\n1-ASCII Dönüştürme\n2-Sezar Şifreleme\n3-Sezar Şifre Çözme\n0-Programı Kapat")
    deger = input("Seçiminiz: ")
    return

#İşlemlerde kullanacağımız metni programa tanımlamayı sağlar, eğer ki boş metinle sonraki işleme geçilmeye çalışırsa da bunu önleyen aşağıdaki while döngüsü de fonksiyonda bulunmakta.
def metin_al():
    global metin 
    metin = input("Metni girin: ")
    while metin == "":
        print("Boş metin girdiniz. Lütfen en az bir karakter yazın.")
        metin = input("Metni girin: ")
    print()
    return metin

#ASCII dönüşümleri bu fonksiyonda ekrana yazılır. ASCII dışı bir karakter olduğunda bunu bize uyaran else bloğudur.
def ascii_tablosu_goster(metin):
    print("Karakter |   Onluk | İkilik   | Not")
    print("---------+---------+----------+---------------------------")
    for karakter in metin:
        kod = ord(karakter)
        if kod <= ascii_sinir:
            ikilik = ikilik_sistem(kod)
            aciklama = ""
        else:
            ikilik = "-"
            aciklama = "ASCII dışı (Unicode kodu)"
        gorunum = karakter_gorunumu(karakter)
        print(f"{gorunum:<8} | {kod:>7} | {ikilik:<8} | {aciklama}")
# Yukarıdaki print kodu içindeki '>' ve '<' sembolleri dönüşümleri sağa ve sola hizalarken, sayılar sütun genişliğini (karakter sayısını) belirler.

#Fonksiyon karakterleri ikilik sisteme dönüştürür. Daha sonrasında 8 bitlik olarak düzgün okunması için 8 bit olana kadar sıfıra sol eklenir.
def ikilik_sistem(sayi):
    ikilik = ""
    while sayi > 0:
        kalan = sayi % 2
        ikilik = str(kalan) + ikilik
        sayi = sayi // 2
    while len(ikilik) < 8:
        ikilik = "0" + ikilik
    return ikilik

#ASCII tablosunda boşluğu belirtir ve ekrana yazılmayan kontrol tuşlarını da ayrıca belirtmeyi sağlar.
def karakter_gorunumu(karakter):
    kod = ord(karakter)
    if karakter == " ":
        return "boşluk"
    elif kod < 32 or kod == 127:
        return "kontrol"
    else:
        return karakter

#Sezar şifreleme ya da çözmede gereken anahtar değeri almamızı sağlar.
def anahtar_al():
    global key
    while True:
        giris = input("Lütfen Anahtar Bir Değer Giriniz(Örn. 3): ")
        if giris.isdigit():
            key = int(giris)
            return
        print("Lütfen bir tam sayı giriniz!")

#Metindeki her karakteri karakter_kaydir ile kaydırıp şifreli metni oluşturur.
def sezar_sifreleme(message, anahtar):
    global sonuc_metin
    for karakter in message:
        sonuc_metin += karakter_kaydir(karakter, anahtar)
    return

#Sezar çözme aslında şifreleme işlemidir. Tek farkı biri ileri doğru yaparken diğeri geri doğru yapar.
def sezar_cozme(message, anahtar):
    return sezar_sifreleme(message, -anahtar)

#Girilen metindeki karakterleri anahtar değer kadar öteler.
def karakter_kaydir(karakter, key):
    #"Z'den sonra A'ya dönmek için 26'ya göre mod alınır. harf_sayisi değeri de 26'ya eşittir.
    if "A" <= karakter <= "Z":
        sira = ord(karakter) - ord("A")
        yeni_sira = (sira + key) % harf_sayisi
        return chr(yeni_sira + ord("A"))
    elif "a" <= karakter <= "z":
        sira = ord(karakter) - ord("a")
        yeni_sira = (sira + key) % harf_sayisi
        return chr(yeni_sira + ord("a"))
    else:
        return karakter

#Her bir işlem bittikten sonra farklı bir işlem yapılıp yapılmayacağını sorar, evet ise yeni işlem başlar, hayır ise program sonlandırılır.
def tamam_devam():
    while True:
        karar = input("Tekrar İşlem Yapmak İster Misiniz? (1-Evet, 2-Hayır): ")
        if karar == "1":
            return True
        elif karar == "2":
            return False
        else:
            print("Lütfen geçerli bir değer giriniz!")

#Sonsuz döngüdür, kullanıcı 0 seçtiğinde ya da devam etmek istemediğinde break ile çıkılır.
while True:
    giris_menusu()
    
    #Bu döngü içinde sonuc_metin her zaman sıfırlanır. Bunun sebebi de eski işlemden kalan sonucun tekrar önümüze gelmemesi içindir.
    sonuc_metin = ""
    
    #ASCII Dönüştürme işlemini seçmemizi sağlayan ve sırayla gerekli fonksiyonları getiren bloktur.
    if deger == "1":
        print("ASCII Dönüştürme")
        metin_al()
        ascii_tablosu_goster(metin)

    #Sezar Şifreleme işlemini seçmemizi sağlayan ve sırayla gerekli fonksiyonları getiren bloktur.
    elif deger == "2":
        print("Sezar Şifreleme")
        metin_al()
        anahtar_al()
        sezar_sifreleme(metin, key)
        print(f"Şifreli metniniz: {sonuc_metin}")

    #Sezar Şifre Çözme işlemini seçmemizi sağlayan ve sırayla gerekli fonksiyonları getiren bloktur.
    elif deger == "3":
        print("Sezar Şifre Çözme")
        metin_al()
        anahtar_al()
        sezar_cozme(metin, key)
        print(f"Çözülmüş metniniz: {sonuc_metin}")

    #Programdan çıkma işlemini seçtiğimizi belirten ve While döngüsünü kırıp programı bitiren bloktur.
    elif deger == "0":
        break

    #Geçersiz bir seçim yapıldığında uyarı verip tekrar seçim yapmamızı sağlayan bloktur.
    else:
        print("Geçersiz seçim!")
        continue

    #İşlem sonunda yeni bir işlem yapmayıp çıkmaya karar verdiğimizde While döngüsünü kırıp programdan çıkmamızı sağlayan bloktur.
    if not tamam_devam():
        break

#Program sonlandırılmadan hemen önce programın kapatıldığını belirtir.
print("Program kapatıldı.")