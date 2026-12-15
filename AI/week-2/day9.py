# Week 2 – Day 8: Introduction to APIs and HTTP

#API stand for -Application Programining Interface
#It allows two different applications to communicate with each other.

#act as the mediator between the client and the server
# Term	    Meaning
# Client	Application sending the request
# Server	Application processing the request
# Request	Message sent by the client
# Response	Message returned by the server


# What is HTTP
# HTTP stands for Hypertext Transfer Protocol.
# It is a communication protocol used to transfer information between clients and servers.

# For example:
# When you open a website, your browser sends an HTTP request to a server,
# and the server sends back a response.


# Method	Purpose	                Example
# GET	    Retrieve data	        View student details
# POST	    Create data	            Add a new student
# PUT	    Update data	            Replace student details
# PATCH	    Partially update data	Update student email
# DELETE	Delete data	            Remove a student


#Some of the important http status codes
# Whenever a server responds to a request, it sends a status code.
# These codes tell us whether the request was successful or something went wrong.

# Status code	    Meaning
#   200	            OK – Request successful
#   201	            Created – New resource created
#   204	            No Content – Successful, no response body
#   400	            Bad Request
#   401	            Unauthorized – Authentication required or invalid
#   403	            Forbidden – Access not allowed
#   404	            Not Found
#   500	            Internal Server Error



#What is REST API
# REST stands for Representational State Transfer.
# It is an architectural style used to design APIs.
# REST APIs commonly use HTTP methods to interact with resources.

# A REST API commonly exchanges information using JSON.


# POSTMAN Activity
# Create new HTTP Request
# GET --> https://jsonplaceholder.typicode.com/posts/1
{
    "userId": 1,
    "id": 1,
    "title": "sunt aut facere...",
    "body": "quia et suscipit..."
}
# # POST --> https://jsonplaceholder.typicode.com/posts
{
    "title": "Learning APIs",
    "body": "My Day 8 AI Engineering practice",
    "userId": 1
}

