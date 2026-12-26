entered_nums_count = 0
zerositoation = 0
while True:
    try:
        user_num_entered=int(input("lütfen bir sayıy giriniz(exist=0)="))
        if (user_num_entered != zerositoation):
            entered_nums_count += 1
        break
    except ValueError: 
            print("lütfen geçerli bir değer girniniz!!")

biggest_num = user_num_entered
user_num_entered_sum = 0
user_num_entered_sum +=user_num_entered
smaller_num = user_num_entered
biggest_num_cift = user_num_entered
biggest_num_tek = user_num_entered
çift_num_sum = 0
tek_num_sum = 0
if (user_num_entered != zerositoation):
    while True:
        try :
            if (user_num_entered % 2 == 0):
                çift_num_sum += user_num_entered
            user_num_entered=int(input("lütfen bir sayıy giriniz(exist=0)="))
            if (user_num_entered != 0):
                entered_nums_count += 1
                user_num_entered_sum += user_num_entered
                if (user_num_entered > biggest_num):
                    biggest_num = user_num_entered

                    if (user_num_entered % 2 == 0):
                        biggest_num_cift = user_num_entered

                if (user_num_entered < smaller_num):
                    smaller_num = user_num_entered
            else:
                break
            
                
        except ValueError:
            print("lütfen geçerli bir değer girniniz!!")
    

if (entered_nums_count == 0):
    print("girilien sayıların ortalaması =yok")
    print(f"en büyük rakam =yok")
    print(f"girilen rakamların sayısı =yok")
    print(f"en küçük rakam =yok")
    print("ortalama =yok")
    print("çift sayıların toplamı =yok")
    print("tek sayıların toplamı =yok")

else:  
    print(f"çift sayıların toplamı ={çift_num_sum}")
    print(f"tek sayıların toplamı ={user_num_entered_sum - çift_num_sum}")
    print(f"ortalma ={user_num_entered_sum/entered_nums_count}")
    print(f"en büyük rakam ={biggest_num}")
    print(f"girilen rakamların sayısı ={entered_nums_count}")
    print(f"en küçük rakam ={smaller_num}")
    if (biggest_num_cift % 2 == 0):
        print(f"en büyük çift sayı ={biggest_num_cift}")
    else:
        print(f"en büyük çift sayı =yok")
