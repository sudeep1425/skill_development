# Week 2 — Day 11: Working with GET Requests using Python

#GET is used 
# GET is used to retrive info from the server

import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)
# - requests is the library.
# - get() sends an HTTP GET request.
# - url is the API endpoint.
# - response stores the server's response.
print(response)
print(response.status_code)
print(response.text)
print(response.json)
print(response.url)
print(response.headers)
#    Property	                    Purpose
# response.status_code	    Returns HTTP status code
# response.text	Returns     response as text
# response.json()	        Converts JSON response into Python data
# response.url	            Returns the requested URL
# response.headers	        Returns response headers

data  = response.json()
print(data[1]["name"])
print(data[0]["address"]["city"])
print(data[0]["company"]["name"])



url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
print(response.status_code)
data = response.json()
for names in data:
    print(names["name"])

# Exercise 2 — Extract user details
# Print each user's:
# - Name
# - Email
# - City
# - Company name
for names in data:
    print("name : x",names["name"])
    print("email : ",names["email"])
    print("city : " ,names["address"]["city"])
    print(names["company"]["name"])

# Exercise 3 — Fetch a particular user
# Use this endpoint:


# https://jsonplaceholder.typicode.com/users/1
# - Fetch user ID 1.
# - Print the name.
# - Print the email.
# - Print the phone number.
# - Print the website.
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
data = response.json()
print(data[0])#this produce all at once, we can also print them seperatley


