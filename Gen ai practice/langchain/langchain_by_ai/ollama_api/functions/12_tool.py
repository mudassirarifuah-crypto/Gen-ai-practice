"""
12 Tool — OLLAMA API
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

from langchain.agents import Tool  # Tool class import karo

def word_count(text: str) -> str:
    count = len(text.split())
    return f"The text has {count} words."

def char_count(text: str) -> str:
    return f"The text has {len(text)} characters."

tools = [
    Tool(
        name="WordCounter",
        func=word_count,
        description="Counts words in text. Input is a string."
    ),
    Tool(
        name="CharCounter",
        func=char_count,
        description="Counts characters in text. Input is a string."
    ),
]

print("=== LangChain Tool ===")
for t in tools:
    print(f"Tool: {t.name}")
    print(f"  Description: {t.description}")

test = "Hello world"
print(f"Test with input: '{test}'")
print(f"  {word_count(test)}")
print(f"  {char_count(test)}")

print("description field critical hai - LLM ise padhkar tool select karta hai")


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
#         uv run ollama_api/functions/12_tool.py
# Expected Output:
#         Multiple tools created and tested with sample input
# =============================================================