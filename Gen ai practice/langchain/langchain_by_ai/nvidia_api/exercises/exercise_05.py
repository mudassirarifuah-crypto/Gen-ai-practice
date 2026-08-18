# ================================
# TOPIC: Exercise — Conversation Memory Test
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_nvidia_ai_endpoints import ChatNVIDIA  # NVIDIA API ka client
llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # LLM object

from langchain_classic.memory import ConversationBufferMemory  # Buffer memory import

print("=== Conversation Memory Exercise ===")       # Heading

# Buffer memory create karo
memory = ConversationBufferMemory()                 # Memory object banao
print("ConversationBufferMemory created!")          # Confirmation

# Manual memory test (bina LLM call ke)
print("\nManual memory test:")                      # Test heading
memory.chat_memory.add_user_message("Hi, my name is Sara")  # User message
memory.chat_memory.add_ai_message("Hello Sara! How can I help you today?")  # AI reply
memory.chat_memory.add_user_message("What is my name?")  # User question
memory.chat_memory.add_ai_message("Your name is Sara.")  # AI answer

# Memory contents display
print(f"Total messages stored: {len(memory.chat_memory.messages)}")  # Count
print("Conversation History:")                      # History heading
for i, msg in enumerate(memory.chat_memory.messages):  # Har message
    print(f"  [{i}] {msg.type}: {msg.content}")     # Type + content

print(f"\nMemory buffer: {memory.buffer}")           # Buffer content

print("\nChatbot memory system ready for multi-turn conversations!")  # Summary

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/exercises/exercise_05.py
# =============================================================
