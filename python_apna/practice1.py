# Write a program to input 2 numbers and print their sum

a=int(input("Please enter 1st number: "))
b=int(input("Please enter 2nd number: "))

sum = a + b
print("The sum of 2 numbers is",sum)


# WAP to input side of a square & print its area

a=float(input("Please enter side of square in cm: "))
a**=a
print(f"Area of square is {a} cm2")


# WAP to input 2 floating point numbers and print their average

a=float(input("Please enter 1st number: "))
b=float(input("Please enter 2nd number: "))
c=(a+b)/2
print(f"Average : {c}")

# WAP to input 2 int numbers, a and b. Print True if a is greater than or equal to b. if not print false

a=int(input("Please enter 1st number: "))
b=int(input("Please enter 2nd number: "))

# if a>=b:
#     print(True)
# else:
#     print(False)
print(a>=b)
