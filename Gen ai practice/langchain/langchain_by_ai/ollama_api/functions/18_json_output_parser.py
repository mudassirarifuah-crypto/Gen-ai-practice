"""
18 Json Output Parser — OLLAMA API
"""

# Available Ollama Models:
# Chat    : mistral:7b, phi3:mini, gemma4:e4b, deepseek-coder:latest, qwen2:0.5b
# Embedding: bge-large:latest, all-minilm:latest
# Default : mistral:7b
# Change model name neeche LLM setup mein

import os                                      # OS module for environment variables
from dotenv import load_dotenv                 # dotenv se .env file load karne ke liye
load_dotenv()                                  # .env file ko load karo

# --- OLLAMA Setup ----------
from langchain_ollama import ChatOllama               # Ollama (local) ka client import karo
llm = ChatOllama(model="mistral:7b")               # Default model change karo yahan

from langchain_core.output_parsers import JsonOutputParser
from langchain_core.pydantic_v1 import BaseModel, Field

print("=== JsonOutputParser ===")

class Person(BaseModel):
    name: str = Field(description="full name")
    age: int = Field(description="age in years")
    city: str = Field(description="city of residence")

parser = JsonOutputParser(pydantic_object=Person)
print(f"Parser ready with schema: Person")
print(f"  Fields: name, age, city")

format_instructions = parser.get_format_instructions()
print(f"Format instructions:")
print(f"  {format_instructions[:150]}...")

print("Usage in LCEL:")
print("  prompt = ChatPromptTemplate(...)")
print("  chain = prompt | llm | parser")
print("  result = chain.invoke({'query': 'John is 28 and lives in Berlin'})")
print("  # result = {'name': 'John', 'age': 28, 'city': 'Berlin'}")


# =============================================================
# HOW TO RUN THIS FILE
# =============================================================
# Step 1: Make sure you are in the project root folder:
#         cd langchain_by_ai
# Step 2: Install all packages using UV:
#         uv pip install -r requirements.txt
# Step 3: Add your API key in the .env file:
#         (Ollama runs locally - no API key needed)
# Step 4: Run this file:
#         uv run ollama_api/functions/18_json_output_parser.py
# Expected Output:
#         JsonOutputParser with Pydantic schema explained
# =============================================================