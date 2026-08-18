"""
04 Llm Chain — OLLAMA API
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

# Prompt template banao
template = PromptTemplate(
    input_variables=["topic"],
    template="Explain {topic} in simple words."
)
print("=== LLMChain ===")
print(f"Template: {template.template}")
topic = "Machine Learning"
formatted = template.format(topic=topic)
print(f"Formatted Prompt: {formatted}")
print("LLMChain combines prompt + LLM:")
print("  chain = LLMChain(llm=llm, prompt=template)")
print("  result = chain.run(topic='ML')")
print("NOTE: LLMChain is the classic approach.")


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
#         uv run ollama_api/functions/04_llm_chain.py
# Expected Output:
#         LLMChain structure explained with formatted prompt
# =============================================================