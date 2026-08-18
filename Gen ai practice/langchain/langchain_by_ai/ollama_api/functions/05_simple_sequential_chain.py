"""
05 Simple Sequential Chain — OLLAMA API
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

# Chain 1: Summarization
summarize_prompt = PromptTemplate(
    input_variables=["text"],
    template="Summarize this: {text}"
)
print("=== SimpleSequentialChain ===")
print("Chain 1 (Summarize) template:")
print(f"  {summarize_prompt.template}")

# Chain 2: Translation
translate_prompt = PromptTemplate(
    input_variables=["text"],
    template="Translate to Hindi: {text}"
)
print("Chain 2 (Translate) template:")
print(f"  {translate_prompt.template}")

input_text = "LangChain is an amazing framework"
print(f"Input: {input_text}")
print("Flow: Chain1 output -> Chain2 input")
summarized = summarize_prompt.format(text=input_text)
print(f"After Chain1: {summarized}")
translated = translate_prompt.format(text="[summary from chain1]")
print(f"After Chain2: {translated}")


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
#         uv run ollama_api/functions/05_simple_sequential_chain.py
# Expected Output:
#         Two chains connected sequentially with flow demonstration
# =============================================================