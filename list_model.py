import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

print("API Key Loaded:", api_key is not None)

client = genai.Client(api_key=api_key)

try:
    print("\nAvailable Models:\n")
    for model in client.models.list():
        print(model.name)
except Exception as e:
    print("ERROR:")
    print(e)