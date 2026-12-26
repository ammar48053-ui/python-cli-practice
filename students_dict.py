student = {}
x = 0

while True:
    stop_state = input("if you want to stop just write x else if you want to cuntinue write any key=")
    if (stop_state == "x"):
        break
    else:
        stud_name = input("student name=")
        stud_age =  int(input("student grade="))
        x = x+1
        student[f'student garde{x}'] = stud_age
        student[f'student name{x}'] = stud_name



if (x == "x"):
    print("no student's data entered")
print(student)