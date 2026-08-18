"""
Exercise 03 — OLLAMA API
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

from langchain.prompts import ChatPromptTemplate  # ChatPromptTemplate import karo
from langchain.schema.output_parser import StrOutputParser  # StrOutputParser import karo

# Prompt template banao
prompt = ChatPromptTemplate.from_template(          # ChatPromptTemplate from template
    "Summarize this in one sentence: {text}"        # Template with text variable
)

print("=== LCEL Chain Setup ===")                  # Heading
print("Chain components:")                         # Chain components heading
print("  1. prompt = ChatPromptTemplate")           # Component 1
print("  2. llm = ChatOpenAI (or other model)")     # Component 2
print("  3. parser = StrOutputParser")              # Component 3
print("")                                           # Blank line
print("Chain structure: prompt | llm | parser")     # LCEL pipe structure
print("")                                           # Blank line

# StrOutputParser example
parser = StrOutputParser()                          # Output parser banao
sample_text = "LangChain is a framework for building LLM applications."  # Sample text
print(f"Sample input text: {sample_text}")          # Input print karo
print(f"Parser ready: {type(parser).__name__}")     # Parser type print karo
print("LCEL chain invoke karega: prompt -> llm -> parser")  # Flow explain
print("Output: parsed string response from LLM")     # Expected output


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
#         uv run ollama_api/exercises/exercise_03.py
# Expected Output:
#         LCEL chain structure explained with parser setup
# =============================================================