"""
05 Memory — OLLAMA API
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
from langchain.memory import ConversationSummaryMemory  # Summary memory import karo
from langchain.memory import ConversationBufferWindowMemory  # Window memory import karo
from langchain.chains import ConversationChain  # ConversationChain import karo

# --- ConversationBufferMemory ---
print("=== ConversationBufferMemory ===")            # Section heading
buffer_memory = ConversationBufferMemory()           # Buffer memory object banao
buffer_memory.chat_memory.add_user_message("Hi, my name is Sara")  # User message add karo
buffer_memory.chat_memory.add_ai_message("Hello Sara! Nice to meet you")  # AI response add karo
print("Memory after 1 exchange:")                    # Status print karo
print(buffer_memory.chat_memory.messages)            # Saare messages print karo
print(f"Memory size: {len(buffer_memory.chat_memory.messages)} messages")  # Size dikhao

# ConversationChain with memory
print("\nConversationChain ready with buffer_memory")  # Chain confirmation
# chain = ConversationChain(llm=llm, memory=buffer_memory)

# --- ConversationSummaryMemory ---
print("\n=== ConversationSummaryMemory ===")          # Summary memory section
summary_memory = ConversationSummaryMemory(llm=llm) if 'llm' in dir() else None  # Summary memory banao
print("SummaryMemory compresses long conversations into summaries")  # Explain karo
print("Yeh token usage kam karta hai")                # Hindi mein benefit batayein

# --- ConversationBufferWindowMemory ---
print("\n=== ConversationBufferWindowMemory ===")     # Window memory section
window_memory = ConversationBufferWindowMemory(k=2)   # Window memory with k=2
print("WindowMemory sirf last k turns store karta hai")  # Window concept explain karo
print("Yeh memory aur context ke beech balance banata hai")  # Benefit batayein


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
#         uv run ollama_api/lectures/05_memory.py
# Expected Output:
#         Three memory types explained with examples
# =============================================================