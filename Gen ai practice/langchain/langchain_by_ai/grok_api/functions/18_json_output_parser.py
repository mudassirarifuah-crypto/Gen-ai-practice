# ================================
# TOPIC: JsonOutputParser
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain_core.output_parsers import JsonOutputParser
from langchain_core.pydantic_v1 import BaseModel, Field

print("=== JsonOutputParser ===")

# Pydantic model — JSON ka structure define karo
class Person(BaseModel):
    name: str = Field(description="full name")
    age: int = Field(description="age in years")
    city: str = Field(description="city of residence")

parser = JsonOutputParser(pydantic_object=Person)
print(f"Parser ready with schema: Person")
print(f"  Fields: name, age, city")
print()
print("Usage:")
print("  chain = prompt | llm | parser")
print("  result = chain.invoke({'query': 'John is 28 from Berlin'})")
print("  # result = {'name': 'John', 'age': 28, 'city': 'Berlin'}")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/18_json_output_parser.py
# =============================================================
