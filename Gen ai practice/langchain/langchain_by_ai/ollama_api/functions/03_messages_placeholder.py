"""
03 Messages Placeholder — OLLAMA API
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

from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage

# MessagesPlaceholder ke saath prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])
print("=== MessagesPlaceholder ===")
print(f"Input variables: {prompt.input_variables}")
print("Placeholder 'history' messages ki list inject karega")

# Sample history
history = [
    HumanMessage(content="Hi, I'm Alice"),
    AIMessage(content="Hello Alice! How can I help?"),
]
print(f"Sample history: {len(history)} messages")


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
#         uv run ollama_api/functions/03_messages_placeholder.py
# Expected Output:
#         MessagesPlaceholder structure with sample history
# =============================================================