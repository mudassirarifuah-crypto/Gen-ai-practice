# ================================
# TOPIC: JsonOutputParser with Pydantic
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_core.output_parsers import JsonOutputParser  # JSON parser import
from pydantic import BaseModel, Field  # Pydantic model import

print("=== JsonOutputParser ===")                    # Heading

# Pydantic model define karo
class Person(BaseModel):                             # Data model class
    name: str = Field(description="full name")       # Name field
    age: int = Field(description="age in years")     # Age field
    city: str = Field(description="city of residence")  # City field

# Parser banao with schema
parser = JsonOutputParser(pydantic_object=Person)    # Parser with Person schema
print(f"Parser ready with schema: Person")           # Confirmation
print(f"  Fields: name (str), age (int), city (str)")  # Fields list

# Format instructions dikhao
instructions = parser.get_format_instructions()      # Format instructions
print(f"\nFormat instructions:")                     # Heading
print(f"  {instructions[:150]}...")                  # Preview

# LCEL mein usage
print("\nUsage in LCEL:")                            # Usage heading
print("  prompt = ChatPromptTemplate(...)")           # Prompt
print("  chain = prompt | llm | parser")             # Chain
print("  result = chain.invoke({'query': 'John is 28 and lives in Berlin'})")  # Example
print("  # result = {'name': 'John', 'age': 28, 'city': 'Berlin'}")  # Output

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/18_json_output_parser.py
# =============================================================
