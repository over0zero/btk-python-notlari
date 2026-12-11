"""
uygulama 1: yarı çapı verilen bir dairenin alan ve çevresini hesaplayınız.
alan pi R kare
cevre 2 pi R
uygulama 2: klavyeden girilen km bilgisini mil cinsinden hesaplayınız.
mil=KM/ 1.609344
"""
# pi = 3.14

# r = float(input("yari cap:"))

# alan = pi *(r ** 2)

# cevre= 2 * pi * r

# print("alan: "+str(alan))
# print("cevre: " +str(cevre))

mesafeKM=input("km : ")
mesafeMİL=float(mesafeKM)/1.609344
mesafeMİL= round(mesafeMİL,2)
print("KM= "+str(mesafeKM) + ""+" Mil= "+str(mesafeMİL))
