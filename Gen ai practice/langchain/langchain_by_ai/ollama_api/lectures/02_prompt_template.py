"""
02 Prompt Template — OLLAMA API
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

# Ek simple prompt template banao jismein variables ho
template = PromptTemplate(                     # PromptTemplate object banao
    input_variables=["topic"],                 # Variables define karo jo prompt mein use honge
    template="Explain {topic} simply."         # Actual prompt template jahan {topic} replace hoga
)
# Template ko format karke output dekho
output = template.format(topic="neural networks")  # topic variable ki value set karo
print("Formatted Prompt:")                     # Output heading print karo
print(output)                                  # Final prompt print karo

print("\n--- Exercise: Multi-variable template ---")  # Exercise heading

# Do variables ke saath template banao
blog_template = PromptTemplate(                # Dusra PromptTemplate object banao
    input_variables=["topic", "tone"],         # Do variables define karo
    template='''Write a 3-sentence blog introduction about {topic}.
Use a {tone} tone.
'''
)
blog_prompt = blog_template.format(topic="AI ethics", tone="conversational")  # Dono variables set karo
print(blog_prompt)                             # Final formatted prompt print karo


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
#         uv run ollama_api/lectures/02_prompt_template.py
# Expected Output:
#         Two formatted prompts printed - first simple, second with tone
# =============================================================