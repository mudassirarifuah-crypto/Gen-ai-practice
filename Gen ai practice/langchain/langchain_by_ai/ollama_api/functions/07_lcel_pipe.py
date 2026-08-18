"""
07 Lcel Pipe — OLLAMA API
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

from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain.schema.output_parser import CommaSeparatedListOutputParser

print("=== LCEL Pipe Operator (|) ===")
print("Modern tarika hai chains banane ka")

# Example 1: StrOutputParser ke saath
prompt = ChatPromptTemplate.from_template(
    "Tell me a short story about {topic}"
)
parser = StrOutputParser()
print("Example 1 - StrOutputParser:")
print("  prompt | llm | parser")
print(f"  prompt: {prompt}")
print(f"  parser: {type(parser).__name__}")
print("  invoke({'topic': 'AI'}) -> string output")

# Example 2: CommaSeparatedListOutputParser
list_parser = CommaSeparatedListOutputParser()
print(f"Example 2 - List Parser:")
print(f"  parser: {type(list_parser).__name__}")
print("  Parses comma-separated output into list")

print("LCEL benefits: streaming, composable, type-safe")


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
#         uv run ollama_api/functions/07_lcel_pipe.py
# Expected Output:
#         LCEL pipe operator explained with two parser examples
# =============================================================