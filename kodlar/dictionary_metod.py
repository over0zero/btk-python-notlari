# clear() listedeki tüm elemanları siler
# copy()listenin kopyasını çıkarır 
# get()belirtilen key ile value değeri döndürülür
# items()key value değerlerini liste şeklinde döndürür
# keys()listedeki key bilgilerini liste şeklinde döndürür
# values()listedeki value bilgilerini liste şeklinde döndürür
# pop()belirtilen indek ile elemanı silerr
# popitem()eklenen son key value değerini siler 
# update()güncelleme için kullanılır

yemekTarifi={

    "yemekadi":"musakka",
    "yemektarifi":"tarif açıklaması",
    "resim":"1.jpg"

}

sonuc=yemekTarifi["yemekadi"]

sonuc=yemekTarifi.get("yemekadi")
sonuc=yemekTarifi.keys()
sonuc=yemekTarifi.values()
sonuc=yemekTarifi.items()

#update

# yemekTarifi["yemekadi"]="mantı"
# yemekTarifi.update({"yemekadi2":"mantı"})
# sonuc=yemekTarifi

# yemekTarifi.pop("yemekadi")

# yemekTarifi.popitem()
# yemekTarifi.clear()

#copy


sonuc=yemekTarifi
print(sonuc)