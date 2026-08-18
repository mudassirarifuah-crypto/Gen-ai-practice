"""
09 Conversation Summary Memory — OLLAMA API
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

from langchain.memory import ConversationSummaryMemory  # Summary memory import karo

print("=== ConversationSummaryMemory ===")
print("Summary memory LLM ka use karke conversations ko compress karta hai")
print()
print("Benefits:")
print("  1. Kam token use hota hai")
print("  2. Lambi conversations mein bhi context preserve hota hai")
print("  3. Token limits exceed nahi hoti")

print("Example scenario:")
print("  50-turn conversation -> Summary Memory -> 1 paragraph summary")
print("  Buffer Memory -> 50 messages (high token cost)")
print("  Summary Memory -> 1 summary (low token cost)")

print("Best for: extended chat sessions with limited context windows")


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
#         uv run ollama_api/functions/09_conversation_summary_memory.py
# Expected Output:
#         ConversationSummaryMemory benefits and use cases explained
# =============================================================