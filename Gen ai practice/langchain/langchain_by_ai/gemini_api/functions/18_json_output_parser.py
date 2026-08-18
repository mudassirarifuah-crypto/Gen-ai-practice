# ================================
# TOPIC: JsonOutputParser with Pydantic
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_core.output_parsers import JsonOutputParser  # JSON parser import
from langchain_core.pydantic_v1 import BaseModel, Field  # Pydantic imports

print("=== JsonOutputParser ===")      # Heading print karo
print("JsonOutputParser structured JSON output extract karta hai")  # Hindi explain
print()                                # Empty line

# Pydantic model define karo (schema)
class Person(BaseModel):                # Person class banao
    name: str = Field(description="Person ka full name")  # Name field
    age: int = Field(description="Age in years")  # Age field
    city: str = Field(description="City of residence")  # City field

print("Pydantic Schema (Person):")      # Schema print
print(f"  Fields: name (str), age (int), city (str)")  # Fields list
print()                                # Empty line

# Parser create karo
parser = JsonOutputParser(pydantic_object=Person)  # Parser with schema
print(f"Parser ready with schema: Person")  # Confirmation

# Format instructions
instructions = parser.get_format_instructions()  # Instructions generate
print(f"Format Instructions (preview):")  # Instructions heading
print(f"  {instructions[:200]}...")     # Preview (truncated)
print()                                # Empty line

print("Usage in LCEL:")                # LCEL usage
print("  prompt = ChatPromptTemplate(...)")  # Prompt
print("  chain = prompt | llm | parser")  # Chain
print("  result = chain.invoke({'query': 'John is 28 and lives in Berlin'})")  # Invoke
print("  # result = {'name': 'John', 'age': 28, 'city': 'Berlin'}")  # Output
print()                                # Empty line

print("JsonOutputParser tab use karo jab structured data chahiye")  # Use case

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/18_json_output_parser.py
# =============================================================
