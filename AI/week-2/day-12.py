# Week 2 — Day 12: POST Requests and Sending Data

# - GET: Retrieves information from a server.
# - POST: Sends data to a server, often to create a new resource.

# the POST contains 3 main parts
# A.URL/ENDPOINT - the address when u send info
# B.Headers - Additional info about the request
#C.Request Body - The actual data that u want to send.



#POST using postman
#create a new HTTP request - select post in the dropdown
#https://jsonplaceholder.typicode.com/posts-enter this url in the url section
#select body and select RAW and select JSON
# add the data that need to be added to the server
#example
{
    "title": "My First API Request",
    "body": "I am learning Python API development",
    "userId": 1
}




#the POST program using request library
import requests
url = "https://jsonplaceholder.typicode.com/posts"

data = {
    "title":"Learning API'S",
    "description":"Today i learnt API",
    "userId" : "1"
}

response = requests.post(url,json = data)
print(requests.status_codes)
print(response.json())


#url - store the API end point
#data - stores the data that need to be added to the server
#requests.post() - sends a POST request
# json = data - sends the dictonary as JSON
#response.json() - convert the json data into python data


import requests
url = "https://jsonplaceholder.typicode.com/posts"
data = {
    "title": "Learning APIs",
    "body": "Practising POST requests",
    "userId": 1
}

response = requests.post(url,json = data)
x = response.json()
print(response.status_code)
print(x["title"])
print(x["body"])
print(x["userId"])


#the difference between data== and json==
#   data=	                                                    json=
# Sends form data by default for a dictionary	        Sends JSON data
# Useful for form submissions	                        Useful for JSON APIs
# Does not automatically mean JSON	                    Automatically serializes the dictionary as JSON


# Exercise 1 — Create a post
# - Send a POST request to the posts endpoint.
# - Send a title, body and user ID.
# - Print the status code.
# - Print the complete response.

url = "https://jsonplaceholder.typicode.com/posts"
data = {
    "title" : "Learning",
    "body" : "Day 1 os POST Request.",
    "userId" : 1
}
response = requests.post(url,json=data)
print("Status Code : ",response.status_code)
print("Complete Response : ",response.json())



# Exercise 2 — Extract response details
# - Print the generated ID.
# - Print the title.
# - Print the body.
# - Print the user ID.
result = response.json()
print("Generated ID : ",result["id"])
print("Title : ",result["title"])
print("Body : ",result["body"])
print("User ID : ",result["userId"])


import requests
ttl = input("Enter the title :")
des = input("enter the description :")
url = "https://jsonplaceholder.typicode.com/posts"
data = {
    "userID":1,
    "title" : ttl,
    "body" : des
}
response = requests.post(url,json = data)
print(response.json())


