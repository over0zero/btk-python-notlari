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
print(f"{ogrencino} numaralı {ogrenci["ad"]} ismindeki öğrencinin yaşı {2026 - ogrenci["dogumyili"]} ve not ortalaması {ortalama}")

