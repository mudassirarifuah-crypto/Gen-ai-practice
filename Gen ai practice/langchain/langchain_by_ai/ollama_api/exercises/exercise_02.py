"""
Exercise 02 — OLLAMA API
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
from langchain.prompts import MessagesPlaceholder  # MessagesPlaceholder import karo

# Python tutor persona ke saath chat prompt banao
chat_prompt = ChatPromptTemplate.from_messages([   # ChatPromptTemplate create karo
    ("system", "You are a Python tutor who explains things using simple analogies."),  # System persona
    ("human", "{question}")                         # Human question placeholder
])

# Messages generate karo
messages = chat_prompt.format_messages(             # Messages array banao
    question="What is a decorator?"                 # User ka question
)
print("Generated Chat Messages:")                   # Heading print karo
for msg in messages:                                # Har message ke liye
    print(f"  Role: {msg.type}")                    # Role print karo
    print(f"  Content: {msg.content}")              # Content print karo
    print("-" * 30)                                 # Separator

# Advanced: MessagesPlaceholder ke saath
print("--- With MessagesPlaceholder (for memory) ---")  # Advanced section
advanced_prompt = ChatPromptTemplate.from_messages([      # Advanced prompt
    ("system", "You are a Python tutor."),               # System message
    MessagesPlaceholder(variable_name="history"),         # History placeholder
    ("human", "{question}")                              # Current question
])
print("Advanced prompt with MessagesPlaceholder created!")  # Confirmation
print("Yeh conversation history inject karne ke liye use hota hai")  # Hindi explanation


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
#         uv run ollama_api/exercises/exercise_02.py
# Expected Output:
#         Chat messages with system role and human question printed
# =============================================================