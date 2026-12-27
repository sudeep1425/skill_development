import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Get the directory where main.py exists
BASE_DIR = Path(__file__).resolve().parent

# Load .env from that directory
load_dotenv(BASE_DIR / ".env")

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

print("API Key found:", bool(api_key))

if not api_key:
    print("API key not found!")
else:
    try:
        client = genai.Client(api_key=api_key)

        prompt = input("Enter your question: ")

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
)

        print("\nGemini Response:")
        print(response.text)

    except Exception as e:
        print("Something went wrong:", e)