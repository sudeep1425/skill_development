# Week 2 — Day 10: JSON and Python Requests
# What is JSON?
# JSON stands for JavaScript Object Notation.

# It is a lightweight data format used to store and exchange information between applications.

# example
# {
#     "name": "Sudeep",
#     "age": 21,
#     "branch": "CSE-AIML",
#     "skills": ["Python", "Java", "SQL"],
#     "is_student": true
# }

# JSON is commonly used in APIs because it is readable and supported by many programming languages.
# The important difference is that JSON is a formatted string or document,
# whereas a Python dictionary is an object you can directly work with in Python.


# Nested JSON
#JSON can contain objects inside objects and arrays.

{
    "student": {
        "name": "Sudeep",
        "marks": [85, 90, 92],
        "address": {
            "city": "Hyderabad",
            "state": "Telangana"
        }
    }
}


import json
#the 4 main functions of JSON
#   Function	    Purpose
# json.dumps()	Python object → JSON string
# json.loads()	JSON string → Python object
# json.dump()	Python object → JSON file
# json.load()	JSON file → Python object



# Example 1: Convert Python dictionary into JSON
student = {
    "Name" : "Sudeep",
    "Age" : 21,
    "Roll NO" : 19,
    "Marks" : [78,56,88,58],
    "Subjects" : ["English","Maths","science","chem"]
}

data = json.dumps(student)
print(data)
print(type(data))


# Example 2: Convert JSON string into Python dictionary
x = '{"name":"sudeep","greeting":"hi","question":"how r u?"}'

y = json.loads(x)
print(y)
print(type(y))



# Example 3: Write JSON into a file
with open("student.json","w") as file:
    json.dump(student,file,indent=4)

#4. Read JSON file
with open("student.json","r") as file:
    data = json.load(file)

print(data)
print(data["Name"])



#5. Introduction to Python Requests
# requests is a Python library that allows your Python program to communicate with websites and APIs using HTTP.

import requests
# When Python sends a request, the server returns a response object.
# Attribute / Method	        Purpose
# response.status_code	    Returns HTTP status code
# response.text	Returns     response as text
# response.json()	        Converts JSON response into Python data
# response.headers	        Returns response headers
# response.url	            Returns the requested URL

url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
print(response.status_code)
data = response.json()
print(data)

# 1. import requests imports the library.
# 2. url stores the API endpoint.
# 3. requests.get(url) sends an HTTP GET request.
# 4. response stores the server's response.
# 5. response.json() converts the JSON response into Python objects.
# 6. print(data) displays the returned information.



url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
print(response.status_code)
users = response.json()

for user in users :
    print("Name",user["name"])
    print("Email:", user["email"])
    print("City:", user["address"]["city"])
    print("-------------------")


