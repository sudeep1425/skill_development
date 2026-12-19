# Week 2 — Day 13: API Keys, Environment Variables and Error Handling

#What is a API key
# An API key is a unique string used by an API provider to identify or authenticate an application making requests
# 
import requests

url = "https://api.example.com/weather"

params = {
    "city": "Hyderabad",
    "apikey": "YOUR_API_KEY"
}

response = requests.get(url, params=params)#the API key is sent as a query parameter.

print(response.json())


#we can also provide the API key as the header
headers = {
    "Authorization": "Bearer YOUR_API_KEY"
}



#Environment Variables 
# Environment variables are values stored outside your Python source code that your application can access when it runs.
api_key = "my_secret_api_key"
#for this type of initialization ,who can access the source code can also see the API key

#so we use environment variable to store the api keyy and use it when needed
import os

api_key = os.getenv("API_KEY")

print(api_key)

# os.getenv() retrieves an environment variable.


# STEP 1 : install python-dotenv
# pip install python-dotenv

# STEP 2 : create a project folder
# Day13_API_Practice/
# │
# ├── main.py
# ├── .env
# └── .gitignore

# STEP 3 : Add a variable to .env
API_KEY=my_sample_key_123

# STEP 4 : access it in python ( in main.py)
import os
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("API_KEY")
print(api_key)

# STEP 5 : ptotect your .env file
# in .gitignore, write .env


# Status code	    Meaning
#   200	        OK — request successful
#   201	        Created — resource created
#   400	        Bad Request
#   401	        Unauthorized — authentication required or invalid
#   403	        Forbidden
#   404	        Resource not found
#   429	        Too Many Requests
#   500	        Internal Server Error
#   503	        Service Unavailable


import requests
url = "https://jsonplaceholder.typicode.com/users"
try :
    response = requests.get(url,timeout= 10)
    response.raise_for_status()
    data = response.json()
    print(data)

except requests.exceptions.Timeout :
    print("requests timed out")
except requests.exceptions.ConnectionError:
    print("Check your internet connection")
except requests.exceptions.HTTPError:
    print("HTTP error:", response.status_code)
except requests.exceptions.RequestException as e:
    print("Something went wrong:", e)


# - timeout=10: Stops waiting if the server does not respond within the configured timeout period.
# - raise_for_status(): Raises an HTTPError for unsuccessful HTTP responses.
# - Timeout: Handles requests that time out.
# - ConnectionError: Handles network connection failures.
# - HTTPError: Handles unsuccessful HTTP status codes.
# - RequestException: General parent exception for Requests-related errors.



name  = "Sudeep"
api = sample_api_key_12345
import os
import dotenv 
import load_dotenv
load_dotenv()
name = os.getenv("name")
api_key = os.getenv("api")
unkown = os.getenv("UNKNOWN_VARIABLE")
print(name)
print(api_key)
print(unkown)
if api_key:
    print("API key is available")
else:
    print("none")
    