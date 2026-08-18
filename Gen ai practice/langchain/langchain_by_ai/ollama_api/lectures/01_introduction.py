"""
01 Introduction — OLLAMA API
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

# LangChain ek powerful framework hai jo LLM-based applications banane mein madad karta hai
# Is lecture mein hum LangChain ke basic concepts samjhenge
print("LangChain Learning Mentor - Introduction")  # Introduction print karo
print("=" * 50)                                    # Separator line print karo
print("LangChain ek open-source framework hai")     # Framework ka description
print("jo LLM-based applications banane mein use hota hai")  # Use case batayein
print("Yeh chain-of-thought, RAG, agents, etc. support karta hai")  # Features batayein
print("=" * 50)                                    # Separator line print karo
print("Key Features:")                             # Features ka heading
print("1. Prompt Templates - Dynamic prompts banayein")  # Feature 1
print("2. Chains - Multi-step pipelines banayein")       # Feature 2
print("3. Memory - Conversation history store karein")   # Feature 3
print("4. Agents - Autonomous decision making")          # Feature 4
print("5. RAG - Retrieval-Augmented Generation")         # Feature 5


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
#         uv run ollama_api/lectures/01_introduction.py
# Expected Output:
#         Framework introduction with key features list
# =============================================================