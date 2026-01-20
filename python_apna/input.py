name=input("enter your name: ")
gender = input("Enter your gender: M or F : ")
marital_status = input("Are you Married (Y or N) : ")
age = int(input("Please enter your age"))
print(age)
if gender=="M":
    print("Welcome, Mr.",name)
elif gender=="F" and marital_status == "Y":
    print("Welcome, Mrs.",name)
else:
    print("Welcome, Ms.",name)
