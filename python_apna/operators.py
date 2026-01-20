# arithmetic operators
def arith():
    a=5
    b=2

    print(a+b)
    print(a-b)
    print(a*b)
    print(a/b)
    print(a%b)  #remainder
    print(a**b) #power of (a^b)
    return

arith()

#Relational Operators

def relation():

    a=50
    b=20

    print(a==b)
    print(a!=b)
    print(a>=b)
    print(a<=b)
    print(a>b)
    print(a<b)
    return

relation()


# assignment operator

def assignment():
    num = 10
    num = num + 10
    num+=10
    print("num:",num)
    num-=10
    print("num:",num)
    num*=5
    print("num:",num)
    num/=5
    print("num:",num)
    num %=6
    print("num:",num)
    num**=2
    print("num:",num)
    return

assignment()


#logical operators

def logical():
    a=50
    b=30
    print(not False)
    print(not True)
    print(not (a>b))

    val1 = True
    val2= False
    print("and operator: ",val1 and val2)
    print("or operator: ",val1 or val2)
    print("OR operator:", (a==b) or (a>b))
    return

logical()