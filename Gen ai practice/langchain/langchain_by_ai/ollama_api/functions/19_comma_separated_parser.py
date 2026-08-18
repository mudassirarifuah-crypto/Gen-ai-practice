"""
19 Comma Separated Parser — OLLAMA API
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

from langchain.output_parsers import CommaSeparatedListOutputParser

print("=== CommaSeparatedListOutputParser ===")
parser = CommaSeparatedListOutputParser()
print(f"Parser type: {type(parser).__name__}")

instructions = parser.get_format_instructions()
print(f"Format instructions: {instructions}")

sample_output = "apple, banana, orange, grape"
parsed = parser.parse(sample_output)
print(f"Sample input: '{sample_output}'")
print(f"Parsed output: {parsed}")
print(f"Type: {type(parsed)}")
print(f"List length: {len(parsed)} items")

print("Useful for: list generation, bullet points, item extraction")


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
#         uv run ollama_api/functions/19_comma_separated_parser.py
# Expected Output:
#         CommaSeparatedListOutputParser parsing example
# =============================================================