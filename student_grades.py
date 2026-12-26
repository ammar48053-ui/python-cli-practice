mydict = {

}
myöğrenci = []
myöğrencinotu = []
öğrenci = input("lütfen öğrenci adını giriniz(bitirimek işin x)=")
myöğrenci.append(öğrenci)
while True:
    if (öğrenci == 'x'):
        break
    while True:
        öğrencinotu = int(input("lütfen öğrenci matematik notunu giriniz="))
        if (öğrencinotu <= 100 and öğrencinotu >= 0):
            break
        print("öğrenci notunu yanlış girdiniz tekrar deneyiniz")
    mydict[öğrenci] = {
        "matematik" : öğrencinotu,
    }
    öğrenci = input("lütfen öğrenci adını giriniz(bitirimek işin x)=")
    myöğrencinotu.append(öğrencinotu)
    myöğrenci.append(öğrenci)
del myöğrenci[-1]
öğrencisaısı = len(myöğrenci)
x = 0
toplam = 0
while True:
    if (öğrencisaısı == x):
        break
    print(myöğrenci[x] ,end="")
    print(f"-->{myöğrencinotu[x]}" ,end="")
    if (myöğrencinotu[x] >= 90):
        print(" AA")
    elif (myöğrencinotu[x] >=75 and myöğrencinotu[x] < 90):
        print(" AB")
    elif (myöğrencinotu[x] >= 50 and myöğrencinotu[x] < 75):
        print(" BB")
    elif (myöğrencinotu[x] < 50):
        print(" FF")
    toplam = toplam + myöğrencinotu[x]
    x=x+1
print(f"sınıf ortalması = {toplam/öğrencisaısı}")
