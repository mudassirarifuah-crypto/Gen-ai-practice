"""
17 Str Output Parser — OLLAMA API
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

from langchain.schema.output_parser import StrOutputParser  # StrOutputParser import karo

print("=== StrOutputParser ===")
parser = StrOutputParser()
print(f"Parser type: {type(parser).__name__}")
print(f"Parser ready: {parser}")

print("Usage in LCEL:")
print("  chain = prompt | llm | parser")
print("  result = chain.invoke({'topic': 'AI'})")
print("  # result is a string")

print("Key features:")
print("  1. LLM AIMessage se content extract karta hai")
print("  2. LCEL mein common final step hai")
print("  3. Streaming support karta hai")

print("Sabse simple parser - sirf text extract karta hai")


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
#         uv run ollama_api/functions/17_str_output_parser.py
# Expected Output:
#         StrOutputParser features and LCEL usage explained
# =============================================================