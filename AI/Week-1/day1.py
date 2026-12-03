print(10)
a = 10
b = 40
print(a+b)


name = "Sudeep"
ini = "G"
print(ini+"."+name)


name = input("Enter u r name ")
print("Name "+name)


# variable naming rules:

# Variable names can contain letters, numbers and underscores.

# They cannot start with a number.

# Spaces are not allowed.

# Variable names are case-sensitive.

# Python keywords cannot be used as variable names.

x = 10
print(x)
x = "fel"


x = "10"
y = int(x)
print(y)
print(type(y))

z = 20
yu = str(z) #int to str conversion
print(type(yu))



#Take two numbers as input and print their sum.
a = int(input("Enter a number "))
b = int(input("Enter another number "))
print("Sum of two numbers is ", a+b)

f,g,h = 10,20,30
print(f,g,h)


x = 3 + 4j
print(x)
print(type(x))


print(f/g)


print(10/3)#division
print(10//3) #floor division
print(10%3) #modulus
print(10**3) #exponentiation
print(10**0.5) #square root


n = 10
if n % 2 == 0:
    print("Even")
else:
    print("Odd")



age = 20
print(age > 18 and age < 25) #comparision operators

fruits = ["apple", "banana", "mango"]

print("orange" not in fruits)