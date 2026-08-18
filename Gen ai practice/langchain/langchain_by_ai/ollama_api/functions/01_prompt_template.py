"""
01 Prompt Template — OLLAMA API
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

from langchain.prompts import PromptTemplate  # PromptTemplate class import karo

# Basic PromptTemplate example
template = PromptTemplate(                         # PromptTemplate object banao
    input_variables=["topic"],                     # Variables define karo
    template="Explain {topic} simply."             # Template string
)
print("=== PromptTemplate ===")                    # Heading print karo
print(f"Template: {template.template}")            # Template print karo
print(f"Variables: {template.input_variables}")    # Variables print karo
formatted = template.format(topic="neural networks")  # Variable set karo
print(f"Formatted: {formatted}")                   # Output print karo

# Multiple variables example
multi_template = PromptTemplate(
    input_variables=["topic", "audience"],
    template="Explain {topic} to a {audience} audience."
)
formatted_multi = multi_template.format(
    topic="Python", audience="beginner"
)
print(f"Multi-variable: {formatted_multi}")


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
#         uv run ollama_api/functions/01_prompt_template.py
# Expected Output:
#         Formatted prompt templates with single and multiple variables
# =============================================================