# ================================
# TOPIC: Agents & Tools
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # LLM object

from langchain.agents import Tool       # Tool class import karo

# --- Custom Tool Functions ---
def count_words(text: str) -> str:      # Tool function 1 - word count
    count = len(text.split())            # Words count karo
    return f"Word count: {count}"        # Result return karo

def count_chars(text: str) -> str:       # Tool function 2 - char count
    return f"Character count: {len(text)}"  # Characters count karo

# --- Tools Create Karna ---
tools = [                                # Tools ki list banao
    Tool(                                # Tool 1 - Word counter
        name="WordCounter",              # Tool ka naam
        func=count_words,                # Tool ka function
        description="Counts words in a given text"  # Tool ka description
    ),
    Tool(                                # Tool 2 - Char counter
        name="CharCounter",              # Tool ka naam
        func=count_chars,                # Tool ka function
        description="Counts characters in a given text"  # Tool ka description
    )
]

print("=== Custom Tools ===")          # Heading print karo
for t in tools:                        # Har tool ke liye
    print(f"Tool: {t.name}")           # Tool name print karo
    print(f"  Description: {t.description}")  # Description print karo
print()                                # Empty line

# --- Manual Tool Testing ---
test_text = "The quick brown fox jumps"  # Test text
print("Manual Tool Test:")              # Testing heading
print(f"  WordCounter('{test_text}'): {count_words(test_text)}")  # Word count test
print(f"  CharCounter('{test_text}'): {count_chars(test_text)}")  # Char count test
print()                                # Empty line

# --- Agent Concept ---
print("=== Agent Concept ===")        # Agent concept heading
print("Agent ek intelligent system hai jo decide karta hai:")  # Agent definition
print("1. Kaunsa tool use karna hai based on user query")  # Step 1
print("2. Kis order mein tools call karne hain")  # Step 2
print("3. Final answer kaise dena hai")  # Step 3
print()                                # Empty line

print("Agent Pattern:")                # Agent pattern explain
print("initialize_agent(tools, llm, agent='zero-shot-react-description')")  # Code pattern
print("Agent tool ka description padh kar decide karta hai kaunsa use karna hai")  # Hindi explain

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/lectures/06_agents_tools.py
# =============================================================
