"""
08 Conversation Buffer Memory — OLLAMA API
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

from langchain.memory import ConversationBufferMemory  # Buffer memory import karo

# Buffer memory create karo
memory = ConversationBufferMemory()                # Memory object
print("=== ConversationBufferMemory ===")

# Messages add karo
memory.chat_memory.add_user_message("Hi there!")
memory.chat_memory.add_ai_message("Hello! How can I assist?")
memory.chat_memory.add_user_message("What's the weather like?")
memory.chat_memory.add_ai_message("I don't have real-time weather data.")

# Display history
print("Conversation History:")
for i, msg in enumerate(memory.chat_memory.messages):
    print(f"  [{i}] {msg.type}: {msg.content}")

print(f"Total messages: {len(memory.chat_memory.messages)}")
print(f"Memory buffer: {memory.buffer}")
print("Yeh saari conversation history store karta hai")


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
#         uv run ollama_api/functions/08_conversation_buffer_memory.py
# Expected Output:
#         Full conversation history stored and printed
# =============================================================