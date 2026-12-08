#For Loop
# For loops is used to iterate over a sequence such as a list, tuple, string or range.
# It executes a block of code once for each item in the sequence

n = 5
for i in range(0, n):
    print(i)

print("\n")

#printing in the list
a = [1, 2, 3, 4, 5]
for i in a:
    print(i)

print("\n")

a = ["geeks", "for", "geeks"]
for idx in range(len(a)):
    print(a[idx])


for i in range(n+1):
    for j in range(i):
        print("*",end = " ")
    print()



#F-string 
#An f-string allows you to insert variables directly inside a string
name = "Sudeep"
age = 25   
print(f"My name is {name} and I am {age} years old.")



#using for loop using step 
#it skips the numbers in between based on the step value provided
for i in range(0, 10, 2):
    print(i,end = " ")
print()


i = 0
while i<=10:
    print(i,end = " ")
    i = i+2
print()

#sum to n natural numbers
n = int(input("Enter a number: "))
sum = 0;
for i in range(1,n+1):
    sum += i
print("Sum of first",n,"natural numbers is:",sum)


for i in range(1,5):
    for j in range(i+1):
        print(j,end = "")
    print()

#Reverse a given number.
# n = int(input("Enter a number: "))
rev = 0 
while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10
print("Reversed number is:",rev)

for i in range(2,51,2):
    print(i,end = " ")


day = input("Enter a day of the week: ")
match day:
    case "monday":
        print("today is monday")
    case "tuesday":
        print("today is tuesday")
    case "wednesday":
        print("today is wednesday")
    case "thursday":
        print("today is thursday")
    case "friday":
        print("today is friday")
    case "saturday":
        print("today is saturday")
    case "sunday":
        print("today is sunday")
    case _:
        print("Invalid day of the week")