#File Handling & JSON in Python



# the basic syntax to open a file
# file = open("filename.txt", "mode") 


# There are four important file modes:
# Mode	Meaning
# "r"	Read an existing file
# "w"	Write to a file (overwrites existing content)
# "a"	Append content at the end
# "x"	creates a new file and opens it for writing (fails if the file already exists)


#writing to a file
file = open("student.txt", "w")

file.write("Name: Mahathi\n")
file.write("Branch: CSE AIML\n")

file.close()



#reading from a file
file  = open("student.txt","r")
print(file.read())
file.close()

# Method	    Purpose
# read()	    Reads the entire file
# readline()	Reads one line
# readlines()	Returns all lines as a list


#reading from a file line by line   
file = open("student.txt","r")
for line in file:
    print(line,end="") 
file.close()


#appending to a file
file = open("student.txt", "a")
file.write("College: GRIET\n")
file.close()

# file  = open("student.txt","r")
# print(file.read())
# file.close()

with open("student.txt","w") as file:
    file.write("Name: sudeep ")
    file.write("reddy\n")
    file.write("Branch: CSM\n")

with open("student.txt","r") as file:
    for line in file:
        print(line,end = " ")


## Exception Handling in File Operations
try:
    with open("geek.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError as e:
    print("Error:", e)



# What is JSON?
# JSON stands for JavaScript Object Notation.
# It is a format used to store and exchange data between applications.

#the library need to be imported to work with JSON data in Python is the json module.
import json

# There are four important methods:
# Method	    Purpose
# json.dump()	Write Python data into a JSON file
# json.load()	Read JSON data from a file
# json.dumps()	Convert Python data into a JSON string
# json.loads()	Convert a JSON string into Python data

#converting Python data into a JSON file
import json
student = {
    "name": "Sudeep",
    "age": 20,
    "branch": "CSE AIML",
    "marks": [85, 90, 78, 92, 88],
    "key" : "abccd"
}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)


#reading from a JSON file
with open("student.json", "r") as file:
    data = json.load(file)

print(data)
print(data["name"])
print(data["marks"])
print(data["key"])


#converting Python data into a JSON string
student = {
    "name": "Mahathi",
    "age": 20
}

result = json.dumps(student)

print(result)
print(type(result))



#converting a JSON string into dictionary
data = '{"name": "Mahathi", "age": 20}'

result = json.loads(data)

print(result)
print(type(result))
print(result["name"])