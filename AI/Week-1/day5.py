#Functions and exception handling


#functions
# 1. Functions in Python
# A function is a block of reusable code that performs a particular task.

def greet():
    print("Hello! Welcome to Python")

greet()


def add(a, b):
    return a + b
result = add(10, 20)
print(result)

# parameter --> variable listed inside parentheses in function defintion
# argument --> actual value that is sent to the function when it is called

# default parameters
def greet(name="Student"):
    print("Hello ",name)
greet()
greet("Aish")


#there are 2 types of variables in python
#1. Local variable --> A variable that is defined inside a function and can only be accessed
#2. global variable --> A variable that is defined outside a function and can be accessed anywhere in the program


# If you want to modify a global variable inside a function, you can use global.
x = 10

def change():
    global x #convert the local varaible to global variable
    x = 20

change()
print(x)



#square of a number using function
def square(n):
    return n * n

print(square(5))


#nested funtions
def f1():
    s = 'I love GeeksforGeeks'
    def f2():
        print(s)
        
    f2()
f1()



def myFun(x):
    x[0] = 20

b = [10, 11, 12, 13]
print(b)
myFun(b)
print(b)

def myFun2(x):
    x = 20

a = 10
print(a)
myFun2(a)
print(a)

#myFun(x) modifies the first element of the list and lists are mutable, so the original list changes.
# myFun2(x) assigns a new value to x. Integers are immutable, so the original value of a remains unchanged.






#Exception Handling

# Exception Handling allows a program to handle unexpected errors during execution in a controlled way, instead of crashing abruptly.
# It enables programs to detect errors, manage them properly and continue execution wherever possible.


#the basic example
try:
    a = 10 / 0
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")


#the four keywords used in exception handling are:
# try: This block contains the code that may raise an exception.    
# except: This block is executed if an exception occurs in the try block. It can specify the type of exception to catch.
# else: This block is executed if no exception occurs in the try block.
# finally: This block is executed regardless of whether an exception occurred or not. It is often used for cleanup actions.

# try:
#       # Code 
# except SomeException:
#       # Code 
# else:
#      # Code 
# finally:
#     # Code 

try : 
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))
    result = a/b
    print(result)
except ZeroDivisionError:
    print("denominator cannot be 0")
else :
    print(f"division successful {result}")
finally:
    print("execution done")




try:
    x = int('str')
    inv  = 1/x #inverse calculation
except ValueError:
    print("Not Valid")
except ZeroDivisionError:
    print("Zero has no inverse")



##Multiple exceptions can be handled in a single except block by using parentheses to group the exception types.
    a = ["10", "twenty", 30]
try:
    # 'twenty' cannot be converted to int
    total = int(a[0]) + int(a[1])  
    
except (ValueError, TypeError) as e:
    print("Error", e)
    
except IndexError:
    print("Index out of range.")




