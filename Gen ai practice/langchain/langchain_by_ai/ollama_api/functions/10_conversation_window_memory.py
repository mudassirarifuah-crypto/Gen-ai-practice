"""
10 Conversation Window Memory — OLLAMA API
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

from langchain.memory import ConversationBufferWindowMemory

# Window memory with k=2 (sirf last 2 turns)
window_memory = ConversationBufferWindowMemory(k=2)
print("=== ConversationBufferWindowMemory ===")
print(f"Window size (k): {window_memory.k}")

messages = [
    ("user", "Hello"),
    ("ai", "Hi there!"),
    ("user", "How are you?"),
    ("ai", "I'm doing great!"),
    ("user", "What's Python?"),
    ("ai", "Python is a programming language."),
]

for role, content in messages:
    if role == "user":
        window_memory.chat_memory.add_user_message(content)
    else:
        window_memory.chat_memory.add_ai_message(content)

print(f"Total messages added: {len(messages)}")
print(f"Messages stored in memory: {len(window_memory.chat_memory.messages)}")
print("Window memory sirf last k turns store karta hai")
print("Yeh memory aur context ke beech balance banata hai")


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
#         uv run ollama_api/functions/10_conversation_window_memory.py
# Expected Output:
#         Window memory with k=2 showing sliding window behavior
# =============================================================