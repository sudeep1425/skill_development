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
    return x + 10

a = 10
print(a)
y = myFun2(a)
print(y)