user_num = []

while True:

    try:
        
        user_num.append(int(input("(rakam girmeye  başlayiniz exist = -1)=")))
    except ValueError:
        print("geçersiz bir değer giridiniz lütfen tekrar deneyiniz")
    if (user_num[-1] == -1):
        break
    smal_num = user_num[0]
    bigest_num = user_num[0]
    for x in user_num:   
        if (x > bigest_num):
            bigest_num = x
        if (x < smal_num):
            smal_num = x 
        

try:
    print(f"en büyük rakam = {bigest_num} dır \nen küşük rakam = {smal_num}")
except NameError:
    print("kullanıcı rakam girmedi")