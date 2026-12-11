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
