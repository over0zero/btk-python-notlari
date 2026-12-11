title = "python ile programlama dersleri"
# 1- "title " değişkeni içerisinkedi karakter sayısı nedir?
#2-"title "  içerisindeki python kelimesini alın
#3-"title " değişkenin ilk 5 ce son 5 karakterini alın
#4-"title "değişkeni tersten yazdırın 
#5- klavyeden girilen öğrenci bilgilerini göre verilen cümleyi yazdırın
# örnek= serhat yemişen isimli öğrencinin 1.notu 60 ikinci notu 70 ve not ortalamsı 65 olarak hesaplanmıştır.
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