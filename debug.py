# debug_models.py
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

print("Configured with API key (last 4):", os.getenv("GOOGLE_API_KEY")[-4:])
print("\nAvailable models (generateContent):")

try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"  {m.name}")
except Exception as e:
    print("Error listing models:", str(e))