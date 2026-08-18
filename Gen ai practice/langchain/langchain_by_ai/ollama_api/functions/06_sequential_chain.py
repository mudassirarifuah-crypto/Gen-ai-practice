"""
06 Sequential Chain — OLLAMA API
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

from langchain.prompts import PromptTemplate  # PromptTemplate import karo

print("=== SequentialChain (Advanced) ===")
print("SimpleSequentialChain vs SequentialChain:")
print("  Simple: single input/output")
print("  Sequential: multiple named I/O variables")

chain1_prompt = PromptTemplate(
    input_variables=["input_text"],
    template="Summarize: {input_text}"
)
chain2_prompt = PromptTemplate(
    input_variables=["summary"],
    template="Translate this summary: {summary}"
)
print(f"Chain 1 input: input_text")
print(f"Chain 1 output: summary")
print(f"Chain 2 input: summary (from chain 1)")
print(f"Chain 2 output: translated_summary")
print("SequentialChain mein output_key aur input_variables map kar sakte hain")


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
#         uv run ollama_api/functions/06_sequential_chain.py
# Expected Output:
#         SequentialChain with named variables explained
# =============================================================