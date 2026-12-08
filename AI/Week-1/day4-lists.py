#List is a built-in data structure used to store an ordered collection of items.
#They are dynamic, resizable and capable of storing multiple data types.

a = [1, 2, 3, "apple", 4.5]
print(a)

b = list("GFG")
print(b)

students = ["Rahul", "Arjun", "Sudeep", "Kiran", "Ravi"]
print(students)


#List Methods
# append()	Adds an element at the end
# insert()	Adds an element at a specific position
# remove()	Removes a particular value
# pop()	    Removes an element using its index
# sort()	    Sorts the list
# reverse()	Reverses the list
# len()	    Returns the number of elements

#1. apped() method is used to add an item to the end of the list.
a = [1, 2, 3]
a.append(4)
print(a)

#2. insert() method is used to add an item at a specific index in the list.
a = [1, 2, 3]
a.insert(1, 4)
print(a)

#3. extend() method is used to add multiple items to the end of the list.
a = [1, 2, 3]
a.extend([4, 5, 6])
print(a)

# updating the list
a[0] = 10
print(a)

a.remove(3) #3 is index of the list
print(a)

a.pop() #removes last element of the list
print(a)


print(a.sort())#sorts the list in ascending order

# a.reverse()#reverses the list
print(a.reverse())

print(len(a))#length of the list






fruits = ["Apple", "Banana", "Mango", "Orange"]
print(fruits[0])   # Apple
print(fruits[2])   # Mango
print(fruits[-1])  # Orange




# 2. Tuples
# A tuple is similar to a list, but its elements cannot be changed after creation.

student = ("Sudeep", 21, "CSE", 85.5)
print(student)


# colors = ("Red", "Green", "Blue")
# colors[0] = "Yellow"
# print(colors) # This will raise an error because tuples are immutable



tup = ()
print(tup)

# Using String
tup = ('Geeks', 'For')
print(tup)

# Using List
li = [1, 2, 4, 5, 6]
print(tuple(li))

# Using Built-in Function
tup = tuple('Geeks')
print(tup)

# Accessing Tuple Elements
# Tuple elements can be accessed using indexing and slicing, similar to lists.
tup = tuple("Geeks")
print(tup[0])
print(tup[1:4])  
print(tup[:3])

# Tuple unpacking
tup = ("Geeks", "For", "Geeks")

# This line unpack values of Tuple1
a, b, c = tup
print(a)
print(b)
print(c)

tup = tuple('GEEKSFORGEEKS')
print(tup[1:])
print(tup[::-1])#reverse of tuple
print(tup[4:9])

tup = (1, 2, 3, 4, 5)
a, *b,d, c = tup
print(a) 
print(b) 
print(d)
print(c)




# A dictionary in Python stores data in key-value pairs.

# Keys must be unique and immutable, such as strings or numbers.
# Values can be of any data type, including mutable and immutable types.
# Dictionaries allow data to be accessed using keys instead of numeric indexes.
#more like hashmap in other programming languages.


d = {"name": "Kat", "age": 21}

print(d["name"])     # Access using key
print(d.get("age"))  # Access using get()




d = {"name": "Sam"}

d["age"] = 21        # Adding a new key-value pair
d["name"] = "Alex"   # Updating an existing value
print(d)



student = {
    "name": "Sudeep",
    "age": 21,
    "branch": "CSE",
    "cgpa": 8.5
}
print(student)


student = {
    "name": "Sudeep",
    "age": 21,
    "branch": "CSE"
}


#printing all the keys and values of the dictionary
for key, value in student.items():
    print(key, ":", value)


#nested dictionary
students = {
    "student1": {
        "name": "Rahul",
        "marks": 85
    },

    "student2": {
        "name": "Aman",
        "marks": 90
    }
}

print(students["student1"]["name"])
print(students["student2"]["marks"])


subjects = {
    "maths" : {
        "a" : 100,
        "b" : 20
    },
    "physics" : {
        "a" : 90,
        "b" : {
            "c" : 10
        }
    }
}
print(subjects["physics"]["b"]["c"])



#SETS
#A set is a collection that stores unique elements only.
# Stores only unique elements; duplicate values are automatically removed.

numbers = {10, 20, 30, 10, 20}
print(numbers)

#important points about sets
# Sets contain unique elements.
# Sets are mutable.
# Sets do not support indexing.
# Sets are unordered collections.
# Sets can contain different hashable data types.

numbers = {10, 20, 30, 40, 50}
numbers.add(60)  # Adding an element
print(numbers)
numbers.remove(30)  # Removing an element
print(numbers)



#set operations
#union, intersection, difference, symmetric difference
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
print(set1|set2) # Union
print(set1.union(set2)) # Union both are valid
print(set1&set2) # Intersection
print(set1.intersection(set2)) # Intersection both are valid
print(set1-set2) # Difference
print(set2.difference(set1)) # Difference both are valid
print(set1^set2) # Symmetric Difference
print(set1.symmetric_difference(set2)) # Symmetric Difference both are valid




# NumPy Arrays
# NumPy arrays are a part of NumPy library, which is a tool for numerical computing.
# Designed for high-performance operations on large datasets and support multi-dimensional 
#arrays and matrices,making them suitable for complex mathematical computations.

import numpy as np
# a = np.array([1, 2, 3, 4,4,2,3,5,6,3,2,2,4,5,])

# Element-wise operations
# print(a*2)  # Multiply each element by 2
# print(a+3)  # Add 3 to each element

# Multi-dimensional array
res = np.array([[1, 2], [3, 4]])
print(res * 2)

import array 
a = array.array('i',[1, 2, 3, 4,4,2,3,5,6,3,2,2,4,5])
print(a.count(4))   
print(a.reverse())
k = a.reverse()
print(k)


import array
a = array.array('i', [1, 2, 3, 4, 5])
a.reverse()
print(*a)


