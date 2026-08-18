"""
Exercise 05 — OLLAMA API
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
from langchain.chains import ConversationChain  # ConversationChain import karo

print("=== Conversation Memory Exercise ===")     # Section heading

# Buffer memory create karo
memory = ConversationBufferMemory()                # Memory object banao
print("ConversationBufferMemory created!")         # Confirmation print karo

# Manual memory test (without API call)
print("Manual memory test:")                       # Test heading
memory.chat_memory.add_user_message("Hi, my name is Sara")  # User message add karo
memory.chat_memory.add_ai_message("Hello Sara! How can I help you today?")  # AI response add karo
memory.chat_memory.add_user_message("What is my name?")  # Second user message
memory.chat_memory.add_ai_message("Your name is Sara.")  # Second AI response

# Memory contents display karo
print(f"Total messages stored: {len(memory.chat_memory.messages)}")  # Message count
print("Conversation History:")                    # History heading
for i, msg in enumerate(memory.chat_memory.messages):  # Har message loop
    print(f"  [{i}] {msg.type}: {msg.content}")     # Message print karo

print("Memory inspection:")                       # Memory details
print(f"  buffer: {memory.buffer}")                # Buffer content print karo
print(f"  messages count: {len(memory.chat_memory.messages)}")  # Count

# ConversationChain setup (conceptual)
print("ConversationChain(llm=llm, memory=memory, verbose=True)")  # Chain setup
print("Chatbot memory system ready for multi-turn conversations!")   # Confirmation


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
#         uv run ollama_api/exercises/exercise_05.py
# Expected Output:
#         Memory test with conversation history printed
# =============================================================