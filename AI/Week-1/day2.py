name = "sudeep"
surname = 'G'  #single '' or double are allowed for string declaration
print(name+" "+surname)

age = '20'
print(name+" "+surname+" "+age)

print(name[-1]) #last character of string
print(name[5]) #6th character of string
print(name[0:4]) #first 4 characters of string
print(name[0::2]) #first 4 characters of string with step size of 2
print(name[::-1]) #reverse of string


print(name.upper()) #upper case
print(name.lower()) #lower case
print(name.capitalize()) #first letter capital


#formatting string
s = "My name is {} and I am {} years old.".format("Emily", 22)
print(s)


#multiline string
a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""

print(a)


name = "Sudeep"

print(name.upper())
print(name.lower())



#word replacement
message = "I love Java"
print(message)
new_message = message.replace("Java", "Python")

print(new_message)



#word splitting
text = "Python is very useful"
words = text.split()
print(words)

#strip() removes leading and trailing spaces from a string
name = "   Sudeep   "
print(name.strip())



#operators
a = 15
b = 4

print("Addition:", a + b)  

print("Subtraction:", a - b) 

print("Multiplication:", a * b)  

print("Division:", a / b) 

print("Floor Division:", a // b)  

print("Modulus:", a % b) 

print("Exponentiation:", a ** b)