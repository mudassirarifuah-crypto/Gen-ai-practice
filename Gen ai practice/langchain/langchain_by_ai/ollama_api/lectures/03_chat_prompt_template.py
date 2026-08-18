"""
03 Chat Prompt Template — OLLAMA API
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

from langchain.prompts import ChatPromptTemplate  # ChatPromptTemplate class import karo
from langchain.prompts import MessagesPlaceholder  # MessagesPlaceholder import karo

# Chat prompt template banao with system + human messages
chat_prompt = ChatPromptTemplate.from_messages([  # ChatPromptTemplate create karo
    ("system", "You are a helpful Python tutor."),  # System message - AI ka role define karo
    ("human", "{question}")                         # Human message - user ka question with variable
])

# Template ko format karo
messages = chat_prompt.format_messages(            # Messages array generate karo
    question="What is a decorator?"                # question variable ki value do
)
print("Generated Messages:")                       # Heading print karo
for msg in messages:                               # Har message loop karo
    print(f"Role: {msg.type}")                     # Message ka type (system/human) dikhao
    print(f"Content: {msg.content}")               # Message ka content dikhao
    print("-" * 40)                                # Separator print karo

print("\n--- With MessagesPlaceholder ---")        # Advanced example heading

# MessagesPlaceholder ke saath template - memory ke liye
advanced_prompt = ChatPromptTemplate.from_messages([  # Advanced prompt banao
    ("system", "You are a helpful assistant."),       # System message
    MessagesPlaceholder(variable_name="history"),     # History placeholder for memory
    ("human", "{input}")                              # Current user input
])
print("Advanced prompt ready with MessagesPlaceholder")  # Confirmation print karo
print("Yeh memory ke saath chat applications mein use hota hai")  # Use case explain karo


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
#         uv run ollama_api/lectures/03_chat_prompt_template.py
# Expected Output:
#         Two sets of chat messages printed - basic and with placeholder
# =============================================================