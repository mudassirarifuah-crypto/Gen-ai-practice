"""
Exercise 01 — OLLAMA API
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
from langchain.prompts import ChatPromptTemplate  # ChatPromptTemplate import karo
from langchain.schema.output_parser import StrOutputParser  # Output parser import karo

# PromptTemplate example
pt = PromptTemplate(                               # PromptTemplate banao
    input_variables=["topic"],                     # Input variable
    template="Explain {topic} in simple terms."     # Template string
)
print("PromptTemplate ready!")                     # Confirmation print karo
formatted_pt = pt.format(topic="Machine Learning") # Template format karo
print(f"PT Output: {formatted_pt}")                # Output print karo

# ChatPromptTemplate example
cpt = ChatPromptTemplate.from_messages([           # ChatPromptTemplate banao
    ("system", "You are an expert teacher."),      # System role
    ("human", "Teach me about {topic}")            # Human message
])
print("ChatPromptTemplate ready!")                 # Confirmation
messages = cpt.format_messages(topic="Python")     # Messages format karo
for msg in messages:                               # Har message print karo
    print(f"  {msg.type}: {msg.content}")

# Key difference explain karo
print("Difference: PromptTemplate strings ke liye, ChatPromptTemplate multi-role ke liye")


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
#         uv run ollama_api/exercises/exercise_01.py
# Expected Output:
#         Formatted prompts from both template types
# =============================================================