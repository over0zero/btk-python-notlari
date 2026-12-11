# x=10
# y=20

# x=y

# y=30
# print(x,y)

a=["aaaa","bbbb","cccccc"]
b=["ddddd","eeee", "ffffff"]

a=b #adres kopyaladık

print(a,b)

#liste kopyalama 

listeA=[10,20,30]
# listeB=listeA.copy()  #1.yöntem
listeB=list(listeA)    #2.yöntem
listeB[0]=30

print(listeB,listeA)

