num = 0
mylist = [32,54,34,23,76]
del mylist[-1]
mylist.append(67)
mylist.append(9)
while num<len(mylist):
    if (mylist[num] > 30):
        print(mylist[num]) 
    num+=1
while True:
    num -= 1  
    if (num == -1):
        print(end="\n""list has finish")
        break

    print(mylist[num] ,end=" ")
