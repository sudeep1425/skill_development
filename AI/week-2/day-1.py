# Week2 - APIs & Python for AI applications

# Day 8 - Introduction to APIs and HTTP

# API --> Application Programming Interfaces
# allows two diff applications to communicate with each other

# Process
# 1. Client sends request throught API
# 2. API send it to the server
# 3. Server processes the request and sends response to the client through API
# Request --> API --> Response

# API acts as communication interface between application and server

# Term	    Meaning
# Client	Application sending the request
# Server	Application processing the request
# Request	Message sent by the client
# Response	Message returned by the server

# HTTP --> HyperText Transfer Protocol
# communication protocol used to transfer information between clients and servers.

# When you open a website, your browser sends an HTTP request to a server, and the server sends back a response.

# HTTP: Communication without transport encryption.
# HTTPS: HTTP secured using TLS encryption.

# HTTPS Methods
# Method	Purpose	             
# GET	    Retrieve data	
# POST	    Create data	 
# PUT	    Update data 
# PATCH	    Partially update data	 
# DELETE	Delete data	

# HTTP Status Codes
# Whenever a server responds to a request, it sends a status code.
# 200 --> OK - Request Successful
# 201 --> created - New resource created
# 204 --> no content - successful , no response body
# 400 --> bad request
# 401 --> unauthorized - authentication required or invalid
# 403 --> forbidded - access not allowed
# 404 --> not found
# 500 --> internal server error

# 1xx --> informational
# 2xx --> success
# 3xx --> redirection
# 4xx --> client errors
# 5xx --> server errors

# REST API
# Representational State Transfer
# architectural style used to design APIs
# use HTTP methods to interact with resources
# exchanges info using JSON

# POSTMAN
# tool that allows you to send API requests and inspect responses without writing python code
# JSONPlaceholder is a fake testing API. It simulates creating data rather than permanently saving it.

# POSTMAN Activity
# Create new HTTP Request
# GET --> https://jsonplaceholder.typicode.com/posts/1
# {
#     "userId": 1,
#     "id": 1,
#     "title": "sunt aut facere...",
#     "body": "quia et suscipit..."
# }
# # POST --> https://jsonplaceholder.typicode.com/posts
# {
#     "title": "Learning APIs",
#     "body": "My Day 8 AI Engineering practice",
#     "userId": 1
# }

import numpy as np
x = np.array([10,11,12])
print(x.ndim)
x[0]
a = [10,11,12]
print(a)

import numpy as np

x = np.array([10, 11, 12])

print(x)
print(x.ndim)
print(x[0])

x = np.array([[2,3,90],[4,54,10],[7,3,5]])
print(x[0:])
print(x[1][2])
print(x[0,2])
print(x[-1])
print(x[:,1:3])#prints only the 2nd and 3rd element of the matrix
y = np.array([[4,5,2],[6,73,2],[0,3,1]])
print(np.hstack((x,y)))#combines both the arrays row wise combines them horizontally
print(np.vstack((x,y)))#combine both the arrays vertically
p,o = np.hsplit(x,[2])
print(p)
print(o)
i,u = np.vsplit(y,[2])
print(i)
print(u)

index = np.argmax(x)
print(index)
print(x[index])
print(np.max(x))

import pandas as pd
data  = pd.read_csv("students.csv")
print(data)
print(data[2:5])
print(data[data.Age == 19])
print(data.columns)
print(data.Name.unique())
print(data.Age.value_counts())
print(data[data.Age>20])
print(data.describe())
print()