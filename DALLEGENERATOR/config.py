import os

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

print("API Key Loaded:", bool(OPENAI_API_KEY))
