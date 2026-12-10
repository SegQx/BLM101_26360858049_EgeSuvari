# ASCII Dönüştürücü ve Sezar Şifreleme/Çözme Konsolu

## 👤 Öğrenci Bilgileri
- **Ad Soyad:** Ege Suvari
- **Öğrenci Numarası:** 26360859049
- **Ders:** BLM101 Bilgisayar Mühendisliğine Giriş

## 📌 Proje Konusu
**5. Proje - Karakter Temsili ve Metin Gizleme (ASCII Tablosu & Sezar Şifreleme)**

Program, istediğiniz bir metnin karakterlerini ASCII tablosuna dönüştürüp incelemenizi ve herhangi bir metni Sezar Şifreleme tekniği ile şifreleyip çözme olanağı sunuyor.

## 📁 Dosya Yapısı
```text
BLM101_26360859049_EgeSuvari/
├── src/
│   └── project.py   # Programın kaynak kodu
├── sunum.pdf        # Konu anlatım sunumu
└── README.md        # Bu dosya
```

## ⚙️ Kurulum ve Çalıştırma
**Gereksinim:** Python 3.8 veya üzeri. Ek kütüphane gerekmez.

1. Repoyu indirin veya klonlayın:
   ```bash
   git clone https://github.com/SegQx/BLM101_26360859049_EgeSuvari.git
   ```
2. Klasöre girip programı çalıştırın:
   ```bash
   cd BLM101_26360859049_EgeSuvari
   python src/project.py
   ```

## 🖥️ Örnek Kullanım
```text
***********************************************

ASCII Çevirme ve Sezar Şifreleme/Çözme Programı

***********************************************

Gerçekleştirmek istediğiniz işlemi seçin:
1-ASCII Dönüştürme
2-Sezar Şifreleme
3-Sezar Şifre Çözme
0-Programı Kapat
Seçiminiz: 1
ASCII Dönüştürme
Metni girin: BTÜ'ye Herkese Selamlar!

Karakter |   Onluk | İkilik   | Not
---------+---------+----------+---------------------------
B        |      66 | 01000010 | 
T        |      84 | 01010100 | 
Ü        |     220 | -        | ASCII dışı (Unicode kodu)
'        |      39 | 00100111 | 
y        |     121 | 01111001 | 
e        |     101 | 01100101 | 
boşluk   |      32 | 00100000 | 
H        |      72 | 01001000 | 
e        |     101 | 01100101 | 
r        |     114 | 01110010 | 
k        |     107 | 01101011 | 
e        |     101 | 01100101 | 
s        |     115 | 01110011 | 
e        |     101 | 01100101 | 
boşluk   |      32 | 00100000 | 
S        |      83 | 01010011 | 
e        |     101 | 01100101 | 
l        |     108 | 01101100 | 
a        |      97 | 01100001 | 
m        |     109 | 01101101 | 
l        |     108 | 01101100 | 
a        |      97 | 01100001 | 
r        |     114 | 01110010 | 
!        |      33 | 00100001 | 
Tekrar İşlem Yapmak İster Misiniz? (1-Evet, 2-Hayır): 1

***********************************************

ASCII Çevirme ve Sezar Şifreleme/Çözme Programı

***********************************************

Gerçekleştirmek istediğiniz işlemi seçin:
1-ASCII Dönüştürme
2-Sezar Şifreleme
3-Sezar Şifre Çözme
0-Programı Kapat
Seçiminiz: 2
Sezar Şifreleme
Metni girin: Bilgisayar Mühendisliği

Lütfen Anahtar Bir Değer Giriniz(Örn. 3): 3
Şifreli metniniz: Elojlvdbdu Pükhqglvolğl
Tekrar İşlem Yapmak İster Misiniz? (1-Evet, 2-Hayır): 2
Program kapatıldı.
```

## 🧠 Proje ve Algoritma Açıklaması

### Programın Genel Akışı
Program açıldığında `while True` sonsuz döngüsü başlar ve kullanıcıya `giris_menusu()` ile seçim ekranı sunulur. Her yeni işlem öncesinde önceki sonuçların karışmaması için `sonuc_metin` sıfırlanır. Kullanıcı 1, 2 veya 3'ü seçerse ilgili fonksiyonlar çalışır ve işlem sonunda `tamam_devam()` ile devam etmek isteyip istemediği sorulur. Kullanıcı menüden `0` seçerse ya da devam sorusuna `2` (Hayır) derse `break` komutu ile döngü kırılır ve program sonlanır.

### Fonksiyonlar
| Fonksiyon | Görevi |
|---|---|
| `giris_menusu()` | Konsolda gözüken başlangıç ekranını getirir ve yapmak istediğimiz işlemi seçtirir. |
| `metin_al()` | ASCII tablosunda veya Sezar yönteminde kullanacağımız metni bizden ister (boş girişi engeller). |
| `anahtar_al()` | Sezar yönteminde kullanacağımız anahtar sayıyı tam sayı olacak şekilde bizden ister. |
| `ascii_tablosu_goster(metin)` | ASCII dönüşümlerini konsola tablo olarak verir; ASCII dışı Unicode karakterleri de belirtir. |
| `ikilik_sistem(sayi)` | Gönderilen onluk sayısal değeri ikilik sisteme çevirir ve başına sıfır ekleyerek 8 bitlik hale getirir. |
| `karakter_gorunumu(karakter)` | ASCII tablosunda boşluğu ve ekrana yazılmayan kontrol tuşlarını metin olarak belirtmeyi sağlar. |
| `sezar_sifreleme(message, anahtar)` | Metindeki her karakteri `karakter_kaydir` ile kaydırıp şifreli metni oluşturur. |
| `sezar_cozme(message, anahtar)` | Sezar çözme işlemini yapar; şifreleme fonksiyonunu negatif anahtarla çağırır. |
| `karakter_kaydir(karakter, key)` | Girilen metindeki harfleri anahtar değer kadar öteler. |
| `tamam_devam()` | Her işlem bittikten sonra tekrar işlem yapılıp yapılmayacağını sorar; evet ise yeni işlem başlar, hayır ise program sonlandırılır. |

### ASCII ve İkilik Sisteme Dönüştürme
`ord()` komutu bir karakteri ASCII veya Unicode sayısal değerine dönüştürür. Örneğin `"A"` harfi ASCII tablosuna göre `65` değerine eşittir. Kod içinde bu sayı `ikilik_sistem()` fonksiyonuna gönderilir ve sayı 0 olana kadar sürekli 2'ye bölünerek (`sayi // 2`) kalanlar (`sayi % 2`) tersten birleştirilir. Elde edilen `1000001` (7 bit) değerinin başına 8 bit olana kadar `"0"` eklenir ve sonuç `01000001` olarak gösterilir.

### Sezar Şifreleme Algoritması
Harflerin ASCII kodları doğrudan kaydırılırsa `'Z'`'den sonra alfabenin dışındaki sembollere geçilir. Bunu önlemek için önce harfin alfabedeki sırası (0–25 arası) bulunur (`ord(karakter) - ord('A')` veya `'a'`). Anahtar eklendikten sonra alfabenin sonuna gelindiğinde başa dönebilmek için `% 26` (modüler aritmetik) uygulanır. Örneğin `'X'` harfi alfabenin 23. sırasındadır; `3` eklendiğinde `(23 + 3) % 26 = 0` olur ve `0 + ord('A')` ile `'A'` harfine dönülür.

Formül:
```text
yeni_sira = (sira + anahtar) % 26
```

### Şifre Çözme
Şifreleme yaparken harfler ileri ötelenir, çözmede ise geriye ötelenir. Aslında anahtarlar aynıdır; tıpkı evin kapısını kilitleyen ve açan anahtarın aynı olduğu gibi, sadece ne tarafa çevirdiğiniz önemlidir. Bu yüzden `sezar_cozme()`, şifreleme fonksiyonunu `-anahtar` ile çağırır.

### Kısıtlamalar
Türkçe karakterler (ç, ğ, ı, ö, ş, ü) standart ASCII tablosunda yer almadığı için şifrelenmeden olduğu gibi bırakılır. Boşluk ve noktalama işaretleri de kaydırılmaz; bunun sebebi okuma kolaylığı ve insanlar arasında bu işaretlerin belirli bir sırasının olmamasıdır. Örneğin `A`'dan 2 sonra `C`'nin geldiği herkesçe kabul edilirken noktalama işaretlerinin böyle bir sırası yoktur.
