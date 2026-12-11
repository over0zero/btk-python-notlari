# append() listenin sonuna eleman ekler
# clear listedeki tüm elemanları siler
# count() bir değerin listedeki tekrar sayısını döndürür
# index() aranan değerin listedeki ilk index numarasını döndürür
# insert() bekirtilen indeks konumuna eleman ekler 
# pop() belirtilen indeksteki elemaı siler varsayılan son elemandır
# remove() belirtilen değeri listeden siler 
# reverse() liste elemanları tersten sıralar 
# sort() listedeki elemanları sayısal ya da alfabetik sıralar 

sayilar=[7,4,5,7,8,3,2,1,94,0,59,32,49,25]
isimler=["ahmety","cemil","tugba"]
sonuc=min(sayilar)
sonuc=max(sayilar)

sonuc=min(isimler)
sonuc=max(isimler)

sayilar.insert(1,100)
sayilar.append(11)

sayilar.pop()

isimler.remove("ahmety")
sonuc=isimler

sayilar.sort()
sayilar.reverse()


sonuc=sayilar.count(7)

sonuc=sayilar.index(25)
print(sonuc)
