#Numeric Data Types
# In, Python Numeric data types are used to store numeric values.
# It can be an integer, floating number or even a complex number

a = 5
b = 5.0
c = 2 + 4j

print(type(a))
print(type(b))
print(type(c))




# Sequence Data Types
# A sequence is an ordered collection of items, which can be of similar or different data types.
# Elements in a sequence can be accessed using indexing.

# 1.Strings: Strings are sequences of characters enclosed in single or double quotes.
# They are immutable, meaning their values cannot be changed after creation.

s = 'Welcome to the Geeks World'
print(s)
print(type(s))

# access string with index
print(s[1])
print(s[-1])


#2. Lists: Lists are ordered collections of items enclosed in square brackets.
# They can contain elements of different data types and are mutable,
# meaning their values can be changed after creation.

a = [1, 2, 3]
print(a)

b = ["Geeks", "For", "Geeks", 4, 5]
print(b[3])
print(b[-3])


age = 20
if age >= 18:
    print("You are eligible to vote.")
elif age < 18:
    print("You are not eligible to vote.")
else:
    print("Invalid age.")




age = 20
s = "Adult" if age <= 18 else "Minor"
print(s)

