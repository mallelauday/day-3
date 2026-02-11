
num= int(input("enter the number of students:"))
roll="AP24110011605"
marks=[0]*num
failed=0
valid=0
for i in range(num):
    marks[i]= int(input("enter the marks:"))
roll_check=(input("enter the roll:"))
if roll_check != roll:
    print("Roll Number: ", roll_check, "Mismatched", roll)
else:
    for i in range(num):
        marks[i]+=3
        if 90 <= marks[i] <= 100:
            print("Mark: ", marks[i], "-> Excellent")
            valid += 1
        elif 75 <= marks[i] <= 89:
            print("Mark: ", marks[i], "-> Very Good")
            valid += 1
        elif 60 <= marks[i] <= 74:
            print("Mark: ", marks[i], "-> Good")
            valid += 1
        elif 40 <= marks[i] <= 59:
            print("Mark: ", marks[i], "-> Avg")
            valid += 1
        elif 0 <= marks[i] <= 39:
            print("Mark: ", marks[i], "-> Fail")
            failed += 1
            valid += 1
        elif marks[i] < 0 or marks[i] > 100:
            print("Mark:", marks[i], "-> Invalid mark")
print("Final marks:", marks)
print("Total Valid Students:", valid)
print("Total Failed Students:" ,failed)
