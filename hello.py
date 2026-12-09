import os
import sys
from dotenv import load_dotenv

load_dotenv()  # reads the .env file in this folder

print("Hello, GenAI!")
print("Python:", sys.version.split()[0])
print("Inside a venv:", sys.prefix != sys.base_prefix)
print("API key loaded:", bool(os.getenv("LLM_API_KEY")))  # never print the key itself