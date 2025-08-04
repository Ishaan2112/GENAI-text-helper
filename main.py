import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load the API key from .env
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env")

# Configure Gemini
genai.configure(api_key=api_key)

# Use correct model name
model = genai.GenerativeModel(model_name="gemini-2.0-flash")

# Get user input
prompt = input("Ask something to Gemini: ")

# Generate response
try:
    response = model.generate_content(prompt)
    print("\nGemini's Response:")
    print(response.text)
except Exception as e:
    print(f"❌ Error: {e}")
