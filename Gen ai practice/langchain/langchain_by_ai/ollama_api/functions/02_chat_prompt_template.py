"""
02 Chat Prompt Template — OLLAMA API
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

# Basic ChatPromptTemplate
chat_prompt = ChatPromptTemplate.from_messages([   # Messages se prompt banao
    ("system", "You are a helpful assistant."),    # System message
    ("human", "{question}")                         # Human message with variable
])
print("=== ChatPromptTemplate ===")                # Heading print karo
messages = chat_prompt.format_messages(             # Messages generate karo
    question="What is LangChain?"                  # Question set karo
)
for msg in messages:                                # Har message ke liye
    print(f"  [{msg.type}] {msg.content}")          # Role aur content print karo

# From_template shortcut
simple = ChatPromptTemplate.from_template(          # Simple template se banao
    "Tell me about {topic}"                        # Template string
)
print(f"From template: {simple}")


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
#         uv run ollama_api/functions/02_chat_prompt_template.py
# Expected Output:
#         Chat messages with system/human roles printed
# =============================================================