# ================================
# TOPIC: Tool Creation and Testing
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # LLM object

from langchain.agents import Tool       # Tool class import

# --- Tool Functions Define ---
def count_words(text: str) -> str:       # Word count function
    count = len(text.split())            # Total words nikaalo
    return f"The text has {count} words."  # Result return

def count_chars(text: str) -> str:       # Character count function
    return f"The text has {len(text)} characters."  # Char count return

def reverse_text(text: str) -> str:      # Text reverse function
    return f"Reversed: {text[::-1]}"     # Reverse text return

# --- Tools Create ---
tools = [                                # Tools ki list
    Tool(                                # Tool 1
        name="WordCounter",              # Unique name
        func=count_words,                # Function reference
        description="Counts words in a given text. Input: a string."  # Important! LLM ise padhega
    ),
    Tool(                                # Tool 2
        name="CharCounter",              # Unique name
        func=count_chars,                # Function reference
        description="Counts characters in a given text. Input: a string."  # Description
    ),
    Tool(                                # Tool 3
        name="TextReverser",             # Unique name
        func=reverse_text,               # Function reference
        description="Reverses a given text string. Input: a string."  # Description
    )
]

print("=== LangChain Tools ===")        # Heading print karo
for t in tools:                         # Har tool ke liye
    print(f"Tool: {t.name}")            # Name print
    print(f"  Description: {t.description}")  # Description print
print()                                # Empty line

# Manual testing
test_input = "Hello world"              # Test input
print("Manual Testing:")                # Testing heading
print(f"  WordCounter('{test_input}'): {count_words(test_input)}")  # Test tool 1
print(f"  CharCounter('{test_input}'): {count_chars(test_input)}")  # Test tool 2
print(f"  TextReverser('{test_input}'): {reverse_text(test_input)}")  # Test tool 3
print()                                # Empty line

print("Important: description field critical hai - LLM ise padhkar tool select karta hai")  # Key tip

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/12_tool.py
# =============================================================
