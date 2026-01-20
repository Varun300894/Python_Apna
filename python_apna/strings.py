str1 = "'this is a quote'"
len2 = len(str1)
print(str1)
print(len2)

#concatenation

str1 = "Hello"
str2 = " World"
final_str = str1+str2
print(final_str)

# len(str)

len2 = len(str1)
print(len2)

str ="Apna College"
print(str[0:4])
print(str[5:len(str)])


str5 = "Apple is good fruit"
print(str5[-4:-2:-1])

str6="My name is Varun"
#str6[0:2] = 'Me'              ###TypeError: 'str' object does not support item assignment
str6.replace('My','me')        ###str.replace() does not modify the original string. It returns a new string with the replacement applied.
print(str6)


str6="My name is Varun"
#str6[0:2] = 'Me'              ###TypeError: 'str' object does not support item assignment
print(id(str6))
str6=str6.replace('My','me')   ##Always reassign if you want to keep the change     
print(str6)
print(id(str6))


lst = [1, 2, 3]  # id remains same for mutable objects id(object) -- unique identifier for object, 
                 # On CPython, this value is the object’s memory address
print(id(lst))

lst.append(4)
print(id(lst))
