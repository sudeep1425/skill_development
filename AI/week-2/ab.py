
import os
from dotenv import load_dotenv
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
    print("api key missing")