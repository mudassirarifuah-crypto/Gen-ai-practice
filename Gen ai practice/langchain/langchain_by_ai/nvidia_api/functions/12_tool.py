# ================================
# TOPIC: Tool Creation
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_nvidia_ai_endpoints import ChatNVIDIA  # NVIDIA API ka client
llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # LLM object

from langchain_classic.agents import Tool  # Tool class import karo

# Custom functions define karo
def word_count(text: str) -> str:                    # Word count function
    count = len(text.split())                        # Words count karo
    return f"The text has {count} words."            # Result return

def char_count(text: str) -> str:                    # Char count function
    return f"The text has {len(text)} characters."   # Result return

# Tools create karo
tools = [                                            # Tools ki list
    Tool(                                            # First tool
        name="WordCounter",                          # Tool ka naam
        func=word_count,                             # Function reference
        description="Counts words in text. Input is a string."  # LLM ke liye description
    ),
    Tool(                                            # Second tool
        name="CharCounter",                          # Tool ka naam
        func=char_count,                             # Function reference
        description="Counts characters in text. Input is a string."  # Description
    ),
]

print("=== LangChain Tool ===")                      # Heading
for t in tools:                                      # Har tool print karo
    print(f"Tool: {t.name}")                         # Name
    print(f"  Description: {t.description}")         # Description

# Manual test
test = "Hello world"                                 # Test string
print(f"\nManual test with input: '{test}'")         # Test heading
print(f"  {word_count(test)}")                       # Word count test
print(f"  {char_count(test)}")                       # Char count test

print("\ndescription field critical hai — LLM ise padhkar tool select karta hai")  # Important note

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/12_tool.py
# =============================================================
