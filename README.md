# BTK Akademi - Python Programlama Notları

Bu repo, BTK Akademi Python eğitimi sürecinde tutulan ders notlarını ve uygulamaları içermektedir. Tüm konular tek sayfada özetlenmiş olup, çalıştırılabilir ham `.py` dosyaları `kodlar/` klasörü altında yer almaktadır.

## İçindekiler

1. [Python'a Giriş ve İlk Değişkenler](#1-pythona-giriş-ve-i̇lk-değişkenler)
2. [Değişken Tanımlama Kuralları](#2-değişken-tanımlama-kuralları)
3. [Uygulama: Değişken Tanımlama ve KDV Hesabı](#3-uygulama-değişken-tanımlama-ve-kdv-hesabı)
4. [Temel Veri Türleri](#4-temel-veri-türleri)
5. [Veri Tipi Dönüşümleri](#5-veri-tipi-dönüşümleri)
6. [Uygulama: Veri Tipi Dönüşümleri](#6-uygulama-veri-tipi-dönüşümleri)
7. [Karakter Dizileri (Strings)](#7-karakter-dizileri-strings)
8. [Uygulama: Karakter Dizileri](#8-uygulama-karakter-dizileri)
9. [String Metotları](#9-string-metotları)
10. [Uygulama: String Metotları](#10-uygulama-string-metotları)
11. [Listelere Giriş (Lists)](#11-listelere-giriş-lists)
12. [Liste Tanımlama ve Temel İşlemler](#12-liste-tanımlama-ve-temel-i̇şlemler)
13. [Uygulama: Listeler](#13-uygulama-listeler)
14. [Liste Metotları](#14-liste-metotları)
15. [Uygulama: Liste Metotları](#15-uygulama-liste-metotları)
16. [Tuple (Demet) Veri Yapısı](#16-tuple-demet-veri-yapısı)
17. [Dictionary (Sözlük) Veri Yapısı](#17-dictionary-sözlük-veri-yapısı)
18. [Uygulama: Dictionary (Öğrenci Kayıt Sistemi)](#18-uygulama-dictionary-öğrenci-kayıt-sistemi)
19. [Dictionary Metotları](#19-dictionary-metotları)
20. [Sets (Kümeler) Veri Yapısı](#20-sets-kümeler-veri-yapısı)
21. [Value ve Referans Tipler](#21-value-ve-referans-tipler)

---

## 1. Python'a Giriş ve İlk Değişkenler
📄 **Dosya:** [`kodlar/ilk_ders.py`](kodlar/ilk_ders.py)

```python
# --- Kullanıcıdan Veri Alma (input) ---
# mesaj=input("isim: ")
# print("merhaba " + mesaj)

# --- Liste Uzunluğu (len) ---
# x=[1,3,4,5,6,7,8,9,]
# print(len(x))

# --- Değişken Tanımlama ve KDV Hesaplama ---
# 2000+2000*%18
urunA_Fiyat= 6000
urunB_Fiyat= 5000
print(urunA_Fiyat+(urunA_Fiyat*0.18))  #ürün A
print(urunB_Fiyat+(urunB_Fiyat*0.18))  #ürün B
```

---

## 2. Değişken Tanımlama Kuralları
📄 **Dosya:** [`kodlar/veri_yapilari.py`](kodlar/veri_yapilari.py)

```python
# --- Temel Değişken Tanımlama ---
sayi1= 20
sayi2=30
# 3sayi=40 => değişken isimleri rakam ile başlayamaz 

# --- İsimlendirme Standartları (camelCase & Case Sensitive) ---
sayi3= 50 
urunFiyati= 1000  #camelcase

YAS=30
yas=10 #casesensitive

# --- Çoklu Değişken Atama ---
x,y,z= 10,20,30
x,y,z=50
```

---

## 3. Uygulama: Değişken Tanımlama ve KDV Hesabı
📄 **Dosya:** [`kodlar/degisken_tanimlama.py`](kodlar/degisken_tanimlama.py)

```python
# --- Müşteri Bilgileri ---
musteri_ad= "serhat"
müsteri_soyad="yemişen",
müsteri_telefon="777777777"
müsteri_email="serhat@gmail"
müsteri_adres="istanbul"

# --- Ürün Bilgileri ---
urun_ad="mouse"
urunFiyat=200

urun_ad2="KLAVYE"
urunFiyat2=500

# --- Toplam Fiyat ve KDV Hesaplama ---
toplam_fiyat=urunFiyat+urunFiyat2 
print("toplamödenen ücret" +str(toplam_fiyat) )

print( "toplamkdv" + str(toplam_fiyat*0.18))

#str(toplam_fiyat)
```

---

## 4. Temel Veri Türleri
📄 **Dosya:** [`kodlar/veri_turleri.py`](kodlar/veri_turleri.py)

* `int`, `float`: Numeric (Sayısal)
* `str`: Text (Metin)
* `bool`: Boolean (`True` / `False`)

```python
# --- Değişken Tanımlama ---
isim= "serhat"
yas=23
agirlik=65.4
ogrenci_mi= True

# --- Veri Tipini Kontrol Etme (type) ---
"""
print(type(isim))
print(type(yas))
print(type(agirlik))
print(type(ogrenci_mi))
"""

# --- Farklı Veri Tiplerini Birleştirip Yazdırma ---
print("ad bilgisi:"+isim+" yas bilgisi" + str(yas)+ " kilo" +str(agirlik)+ " ogrenci mi"+ str(ogrenci_mi))
```

---

## 5. Veri Tipi Dönüşümleri
📄 **Dosya:** [`kodlar/veri_tipiDonusumu.py`](kodlar/veri_tipiDonusumu.py)

```python
# --- Kullanıcıdan Alınan Veriyi Sayıya Çevirme ---
"""sayi1=int(input("sayi 1"))
sayi2=int(input("sayi 2"))
toplam=sayi1+sayi2

print(toplam)"""

# --- int, float ve str Dönüşümleri ---
# x= int("1")
# print(x),
# x= float(10.4)
# # print(x)

# x=str(299.5)

# print(type(x))
# print(x)

# --- Boolean'dan String'e Dönüşüm ---
x=str(True)

print(type(x))
print(x)
```

---

## 6. Uygulama: Veri Tipi Dönüşümleri
📄 **Dosya:** [`kodlar/veri_yapilari_uygulama.py`](kodlar/veri_yapilari_uygulama.py)

```python
"""
Uygulama 1: Yarı çapı verilen bir dairenin alan ve çevresini hesaplayınız.
  - Alan  = pi * r^2
  - Çevre = 2 * pi * r

Uygulama 2: Klavyeden girilen km bilgisini mil cinsinden hesaplayınız.
  - mil = km / 1.609344
"""

# --- Uygulama 1: Dairenin Alanı ve Çevresi ---
# pi = 3.14
# r = float(input("yari cap:"))
# alan = pi *(r ** 2)
# cevre= 2 * pi * r
# print("alan: "+str(alan))
# print("cevre: " +str(cevre))

# --- Uygulama 2: Kilometre - Mil Dönüşümü ---
mesafeKM=input("km : ")
mesafeMİL=float(mesafeKM)/1.609344
mesafeMİL= round(mesafeMİL,2)
print("KM= "+str(mesafeKM) + ""+" Mil= "+str(mesafeMİL))
```

---

## 7. Karakter Dizileri (Strings)
📄 **Dosya:** [`kodlar/karakter_dizileri.py`](kodlar/karakter_dizileri.py)

```python
# --- Karakter Dizilerine Erişim ve Birleştirme ---
# kurum = "BTK"
# print(kurum[0])
# print(kurum[1])
# print(kurum[2])
"""
kurs= "python"
kursaciklama= "güzel kurs"
kurssuresi="20saat"

mesaj= "kursa adı="+""+ kurs+""+ "kurs açıklaması:"+""+ kursaciklama+""+"kurs süresi"+ kurssuresi

print(mesaj[0])
print(mesaj[1])
print(mesaj[3])
print(mesaj[-2])
print(mesaj) """

# --- String Parçalama (Slicing) ---
kurs ="python ile programlama"

# print(kurs[0])
# print(kurs[-1])
# adet = len(kurs)
# print(adet)
# print(len(kurs))
# print(kurs[adet-1])
# print(kurs[0:6])
# print(kurs[:6])
# print(kurs)
# print(kurs[11:])
# print(kurs[11:len(kurs)])
# print(kurs[-10:-1])
# print(kurs[-10:-7])
# print(kurs[0:20:3])
# print(kurs[0:20:4])
# print(kurs[::])   
# print(kurs[::-1]) # tersten yazar

# --- String Formatlama (Concat, format, f-string) ---
ad = "serhat"
soyad= "yemisen"
yas=40
# msj="my name is" +" "+ ad +" "+soyad+ " "+"years old, "+ str(yas)
# msj="my name is {0} i am {1} i am {2}"
# print(msj)

msj=f"my name is {ad} i am {soyad} i am {yas}"
print(msj)
```

---

## 8. Uygulama: Karakter Dizileri
📄 **Dosya:** [`kodlar/strings_example.py`](kodlar/strings_example.py)

```python
title = "python ile programlama dersleri"

# 1- "title" değişkeni içerisindeki karakter sayısı nedir?
# 2- "title" içerisindeki python kelimesini alın.
# 3- "title" değişkeninin ilk 5 ve son 5 karakterini alın.
# 4- "title" değişkenini tersten yazdırın.
# 5- Klavyeden girilen öğrenci bilgilerine göre verilen cümleyi yazdırın.
# Örnek: serhat yemişen isimli öğrencinin 1.notu 60 ikinci notu 70 ve not ortalaması 65 olarak hesaplanmıştır.

print(len(title))
print(title[0:6])
print(title[-5:]) 
print(title[::-1]) 

ad= input("ad")
soyad=input("soyad")
not1= input("not 1 ")
not2= input("not 2")
ortalama=(float (not1) + float(not2 )) /2
sonuc= f"{ad}{soyad}serhat yemişen isimli öğrencinin 1.notu {not1} ikinci notu {not2} ve not {ortalama}"
print(sonuc)
```

---

## 9. String Metotları
📄 **Dosya:** [`kodlar/string_metotlari.py`](kodlar/string_metotlari.py)

```python
mesaj= " python KURSU, btk akademi"

# --- Büyük / Küçük Harf Metotları ---
# sonuc= mesaj.upper()
# sonuc= mesaj.lower()
# sonuc= mesaj.title()
# sonuc= mesaj.capitalize()
# sonuc= "abc".isupper()
# sonuc="abc".islower()

# --- Boşluk Silme ve Parçalama (strip, split) ---
# sonuc=mesaj.strip()
# sonuc= mesaj.split()
# sonuc= mesaj.split()[0]
# sonuc= mesaj.split(",")

# --- Arama, Kontrol ve Değiştirme ---
# sonuc= mesaj.index("akademi")
# sonuc= mesaj.startswith(" p ")
# sonuc= mesaj.endswith("i")
sonuc= mesaj.replace("python", "php")

print(sonuc)
```

---

## 10. Uygulama: String Metotları
📄 **Dosya:** [`kodlar/string_metot_uygulama.py`](kodlar/string_metot_uygulama.py)

```python
kursAdi = "Btk Akademi Python ile Programlama Dersleri"
website = "[https://www.btkakademi.gov.tr/](https://www.btkakademi.gov.tr/)"

# 1- ' Btk Akademi ' karakter dizisinin baş ve sondaki boşluk karakterlerini siliniz.
sonuc=' Btk Akademi '.strip()
print(sonuc)

# 2- kursAdi değişkenindeki tüm karakterleri küçük harfe çeviriniz.
sonuc=kursAdi.lower()

# 3- website değişkeninde kaç tane '.' karakteri vardır?
sonuc=website.count(".")

# 4- website değişkeni 'https' ile mi başlıyor?
sonuc= website.startswith('https')

# 5- website 'tr' ile mi bitiyor?
sonuc= website.endswith('tr')

# 6- kursAdi içerisindeki tüm karakterler harflerden mi oluşuyor?
sonuc= kursAdi.isalpha()

# 7- kursAdi değişkenindeki tüm boşlukları '-' ile değiştiriniz.
sonuc= kursAdi.replace(" ", "-")

# 8- kursAdi değişkenindeki Python kelimesini ReactJs ile değiştiriniz.
sonuc= kursAdi.replace("Python", "ReactJs")

# 9- website değişkeni 'www' içeriyor mu?
sonuc= website.find("www")
sonuc= website.index("www")

# 10- kursAdi değişkenini listeye çeviriniz.
sonuc= kursAdi.split()

print(sonuc)
```

---

## 11. Listelere Giriş (Lists)
📄 **Dosya:** [`kodlar/listeler.py`](kodlar/listeler.py)

```python
# --- String'i Listeye Çevirme ---
# kurum= "btk akademi".split() #str to list
# print(type(kurum))

# --- Temel Liste Tanımlama ---
sayilar= [1,2,3,4,5,6]
print(type(sayilar))

# --- Farklı Veri Tipleriyle Liste ve İndeksleme ---
ogrenci=["çınar","turan",60,70]

print(ogrenci[0])
ortalama=(ogrenci[2]+ogrenci[3])/2
print(ortalama)

# --- İç İçe Listeler (Nested Lists) ---
ogrenciler=["çınar","turan",60,70],["serhat","turan",60,70]
print(ogrenciler[0])
print(ogrenciler[1][0])
```

---

## 12. Liste Tanımlama ve Temel İşlemler
📄 **Dosya:** [`kodlar/liste_tanımlama.py`](kodlar/liste_tanımlama.py)

```python
# --- Liste Oluşturma ve Slicing ---
programlamadilleri= ["pyt", "c",1,True,"go"]
sonuc=programlamadilleri
sonuc=type(programlamadilleri)
sonuc=programlamadilleri[::-1]

# --- Eleman Güncelleme, Uzunluk ve Birleştirme ---
programlamadilleri[-1] = "php"
sonuc=programlamadilleri
sonuc=len(programlamadilleri)

sonuc=programlamadilleri+["aydın","adana"]

# --- Eleman Kontrolü (in), Silme (del) ve Döngü ---
sonuc="pyt" in programlamadilleri 
sonuc="react" in programlamadilleri 
del programlamadilleri[0]

for i in programlamadilleri:
    print(i)

print(sonuc)
```

---

## 13. Uygulama: Listeler
📄 **Dosya:** [`kodlar/liste_uygulamalari.py`](kodlar/liste_uygulamalari.py)

```python
# --- Bölüm 1: Markalar Listesi İşlemleri ---
# 1- "Toyota, Bmw, Renault, Mercedes" elemanlarına sahip markalar isimli bir liste oluşturunuz.
markalar=["Toyota", "Bmw", "Renault", "Mercedes"]

# 2- Liste kaç elemanlıdır?
sonuc=len(markalar)

# 3- Listenin ilk ve son elemanı nedir?
sonuc=markalar[0]
sonuc=markalar[-1]

# 4- "Renault" markasını "Togg" ile güncelleyiniz.
markalar[2]="Togg"
sonuc=markalar

# 5- "Togg" listenin bir elemanı mıdır?
sonuc= "Togg" in markalar

# 6- Listenin ilk 2 elemanını alınız.
sonuc=markalar[0:2]

# 7- Listenin sonuna "Ford" ve "Citroen" markalarını ekleyiniz.
sonuc=markalar+["Ford","Citroen"]

# 8- Listenin son elemanını siliniz.
del markalar[-1]
sonuc=markalar

# --- Bölüm 2: İç İçe Öğrenci Listeleri ---
# 9- Aşağıdaki verileri liste içerisinde saklayınız.
    # öğrenci1: Yiğit Bilgi 2010 [70,80,90]
    # öğrenci2: Ada Bilgi   2011 [70,70,80]
    # öğrenci3: Çınar Turan 2017 [60,60,90]
ogrenci1=["Yiğit Bilgi", 2010,[70,80,90]]
ogrenci2=["Ada Bilgi", 2011,[70,80,80]]
ogrenci3=["Yiğit Bilgi", 2017,[70,80,95]]

ogrenciler=[ogrenci1,ogrenci2,ogrenci3]

# 10- Öğrencilerin yaşlarını hesaplayınız.
yasyigit= 2026 - ogrenci1[1]
yasada=2026-ogrenci2[1]
yascinar=2026-ogrenci3[1]
sonuc=yasyigit,yasada, yascinar

# 11- Öğrencilerin not ortalamalarını hesaplayınız.
notyigit=(ogrenciler[0][2][0]+ogrenciler[0][2][1]+ogrenciler[0][2][2])/3
notada=(ogrenciler[1][2][0]+ogrenciler[1][2][1]+ogrenciler[1][2][2])/3
notcinar=(ogrenciler[2][2][0]+ogrenciler[2][2][1]+ogrenciler[2][2][2])/3

sonuc=notyigit,notada,notcinar
print(sonuc)
```

---

## 14. Liste Metotları
📄 **Dosya:** [`kodlar/list_metod.py`](kodlar/list_metod.py)

| Metot | Açıklama |
| :--- | :--- |
| `append()` | Listenin sonuna eleman ekler |
| `clear()` | Listedeki tüm elemanları siler |
| `count()` | Bir değerin listedeki tekrar sayısını döndürür |
| `index()` | Aranan değerin listedeki ilk index numarasını döndürür |
| `insert()` | Belirtilen indeks konumuna eleman ekler |
| `pop()` | Belirtilen indeksteki elemanı siler (varsayılan son eleman) |
| `remove()` | Belirtilen değeri listeden siler |
| `reverse()` | Liste elemanlarını tersten sıralar |
| `sort()` | Listedeki elemanları sayısal ya da alfabetik sıralar |

```python
sayilar=[7,4,5,7,8,3,2,1,94,0,59,32,49,25]
isimler=["ahmety","cemil","tugba"]

# --- Min ve Max Değerleri Bulma ---
sonuc=min(sayilar)
sonuc=max(sayilar)

sonuc=min(isimler)
sonuc=max(isimler)

# --- Eleman Ekleme ve Silme ---
sayilar.insert(1,100)
sayilar.append(11)

sayilar.pop()

isimler.remove("ahmety")
sonuc=isimler

# --- Sıralama ve Arama Metotları ---
sayilar.sort()
sayilar.reverse()

sonuc=sayilar.count(7)
sonuc=sayilar.index(25)

print(sonuc)
```

---

## 15. Uygulama: Liste Metotları
📄 **Dosya:** [`kodlar/liste_metot_uygulamalri.py`](kodlar/liste_metot_uygulamalri.py)

```python
customers = ["sadikturan","ahmetyilmaz","cinarturan","yigitbilgi"]
order_totals = [12000,13000,5000,15000]

# 1- 'sadikturan' kullanıcı adıyla yapılan 5000 liralık siparişi listeye ekleyiniz.
order_totals.insert(4,4999)
sonuc=order_totals
order_totals.append(5000)
sonuc=order_totals

# 2- Son eklenen siparişi siliniz.
order_totals.pop()
sonuc=order_totals

# 3- Tüm müşteriler için aşağıdaki özet cümleyi yazdırınız.
    # '<username>' isimli müşterinin sipariş toplamı '<10000>' liradır.
sonuc=f" {customers[0]} isimli müşterinin sipariş toplamı '{order_totals[0]}' liradır."
sonuc=f" {customers[1]} isimli müşterinin sipariş toplamı '{order_totals[1]}' liradır."
sonuc=f" {customers[2]} isimli müşterinin sipariş toplamı '{order_totals[2]}' liradır."
sonuc=f" {customers[3]} isimli müşterinin sipariş toplamı '{order_totals[3]}' liradır."

# 4- Müşterileri alfabetik olarak sıralayınız.
customers.sort()
sonuc=customers

# 5- Sipariş toplamlarını azalan şekilde sıralayınız.
order_totals.sort()
order_totals.reverse()
sonuc=order_totals

# 6- En düşük sipariş hangisidir?
sonuc=min(order_totals)

# 7- 'sadikturan' isimli kullanıcının kaç tane siparişi vardır?
sonuc=customers.count("sadikturan")

# 8- Customers listesinden 'ahmetyilmaz' isimli kullanıcıyı siliniz.
customers.remove("ahmetyilmaz")
sonuc=customers

# 9- Listelerdeki tüm içerikleri siliniz.
# customers.clear()
# sonuc=customers

# 10- Kullanıcıdan aldığınız kullanıcı adı ve sipariş toplamlarını listeye ekleyiniz.
username= input ("müşteri adı")
toplam=input(  "toplam ")
customers.append(username)
order_totals.append(toplam)

print(customers)
print(order_totals)
```

---

## 16. Tuple (Demet) Veri Yapısı
📄 **Dosya:** [`kodlar/tuple.py`](kodlar/tuple.py)

```python
# --- List ve Tuple Karşılaştırması ---
my_list=[1,2,3]
my_tuple=1,2,3   # değiştirilemez (immutable)

print(type(my_list))
print(type(my_tuple))

# --- Değiştirilemezlik Örnekleri ---
# my_list[0]=2
# my_tuple[0]=21     # Hata verir
# my_tuple.append(1) # Hata verir

# --- Tuple Metotları ve Dönüşüm ---
sonuc=my_tuple.count(1)
my_tuple2= tuple([1,5,7])
sonuc=my_tuple2
sonuc=type(my_tuple2)

print(sonuc)
```

---

## 17. Dictionary (Sözlük) Veri Yapısı
📄 **Dosya:** [`kodlar/dictionary.py`](kodlar/dictionary.py)

```python
# --- Liste ile Eşleştirme (Alternatif Yöntem) ---
# sehirler=['kocaeli','istanbul']
# plakalar=[41,34]
# print(plakalar[0],sehirler[0])
# print(plakalar[1],sehirler[1])
# print(plakalar[sehirler.index('istanbul')])

# --- Dictionary Tanımlama ve Değer Güncelleme ---
plakalar={
    'kocaeli':41,
    'istanbul':34,
    'izmir':36
}

plakalar['izmir']=35

print(plakalar['istanbul'])
print(plakalar['kocaeli'])
print(plakalar['izmir'])
```

---

## 18. Uygulama: Dictionary (Öğrenci Kayıt Sistemi)
📄 **Dosya:** [`kodlar/dictionary.uygulama.py`](kodlar/dictionary.uygulama.py)

```python
# Aşağıdaki öğrenci bilgilerini dictionary listesinde saklayınız.
    # 101 Yiğit Bilgi 2010 (40,80,90)
    # 102 Ada Bilgi   2012 (80,80,80)
    # 103 Çınar Turan 2017 (70,70,70)
ogrenci={
    101:{
        "ad":"Yiğit ",
        "soyad":"Bilgi",
        "dogumyili":2010,   
        "notlar":[40,80,90]
    },
    102: {
        "ad":"Ada ",
        "soyad":"Bilgi",
        "dogumyili":2012,
        "notlar":[80,80,80]
    },
    103:{
        "ad":"Çınar ",
        "soyad":"Turan",
        "dogumyili":2017,
        "notlar":[70,70,70]
    }
}

# Klavyeden girilen öğrenci numarasına göre aşağıdaki cümleyi yazdırınız.
    # 101 numaralı Yiğit Bilgi ismindeki öğrencinin yaşı 14 ve not ortalaması 70.

ogrencino=int(input("öğrenci no:"))
ogrenci=ogrenci[ogrencino]
ortalama= (ogrenci["notlar"][0]+ogrenci["notlar"][1]+ogrenci["notlar"][2])/3
print(f"{ogrencino} numaralı {ogrenci['ad']} ismindeki öğrencinin yaşı {2026 - ogrenci['dogumyili']} ve not ortalaması {ortalama}")
```

---

## 19. Dictionary Metotları
📄 **Dosya:** [`kodlar/dictionary_metod.py`](kodlar/dictionary_metod.py)

| Metot | Açıklama |
| :--- | :--- |
| `clear()` | Sözlükteki tüm elemanları siler |
| `copy()` | Sözlüğün kopyasını çıkarır |
| `get()` | Belirtilen key ile value değerini döndürür |
| `items()` | Key-value çiftlerini liste şeklinde döndürür |
| `keys()` | Sözlükteki key bilgilerini döndürür |
| `values()` | Sözlükteki value bilgilerini döndürür |
| `pop()` | Belirtilen key ile elemanı siler |
| `popitem()` | Eklenen son key-value çiftini siler |
| `update()` | Güncelleme / ekleme için kullanılır |

```python
yemekTarifi={
    "yemekadi":"musakka",
    "yemektarifi":"tarif açıklaması",
    "resim":"1.jpg"
}

# --- Elemanlara Erişim ---
sonuc=yemekTarifi["yemekadi"]
sonuc=yemekTarifi.get("yemekadi")
sonuc=yemekTarifi.keys()
sonuc=yemekTarifi.values()
sonuc=yemekTarifi.items()

# --- Güncelleme (update) ---
# yemekTarifi["yemekadi"]="mantı"
# yemekTarifi.update({"yemekadi2":"mantı"})
# sonuc=yemekTarifi

# --- Silme (pop, popitem, clear) ---
# yemekTarifi.pop("yemekadi")
# yemekTarifi.popitem()
# yemekTarifi.clear()

# --- Kopyalama (copy) ---
sonuc=yemekTarifi
print(sonuc)
```

---

## 20. Sets (Kümeler) Veri Yapısı
📄 **Dosya:** [`kodlar/sets_list.py`](kodlar/sets_list.py)

* İndekslenemez ve sıralanamaz.
* Elemanlar güncellenemez ve tekrarlanamaz (benzersizdir).
* Eleman eklenebilir ve silinebilir.

```python
meyveler= {"elma","armut","kiraz","elma"}
meyveler2= {"elma","kavun","armut","kiraz","elma"}

# --- Erişim ve Kontrol ---
# sonuc=meyveler[0] # Hata verir (indekslenemez)

# for x in meyveler:
#   print(x)

# sonuc="elma" in meyveler

# --- Eleman Ekleme (add, update) ---
# meyveler.add("karpuz")
# meyveler.update(meyveler2)

# --- Eleman Silme (remove, discard, pop, clear) ---
# meyveler.remove("elma")   # Eleman yoksa hata verir
# meyveler.discard("armut") # Eleman yoksa hata vermez
# meyveler2.pop()

meyveler2.clear()

sonuc=meyveler2
print(sonuc)
```

---

## 21. Value ve Referans Tipler
📄 **Dosya:** [`kodlar/value_referansTipler.py`](kodlar/value_referansTipler.py)

```python
# --- Value Types (Değer Tipler: int, float, str vb.) ---
# x=10
# y=20
# x=y
# y=30
# print(x,y)

# --- Reference Types (Referans Tipler: list, dict vb.) ---
a=["aaaa","bbbb","cccccc"]
b=["ddddd","eeee", "ffffff"]

a=b # Adres kopyalandı (ikisi de aynı listeyi gösterir)
print(a,b)

# --- Liste Kopyalama (Referans Koparma) ---
listeA=[10,20,30]
# listeB=listeA.copy()  # 1. yöntem
listeB=list(listeA)     # 2. yöntem
listeB[0]=30

print(listeB,listeA)
```
````[cite: 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]

Eğer `kodlar/` diye ayrı klasör açmayıp `.py` dosyalarını doğrudan `README.md` ile aynı yere (ana dizine) atacaksan, metin editöründe `kodlar/` yazan yerleri boşlukla değiştirip silebilirsin; linkler direkt ana dizindeki dosyalara gider.
