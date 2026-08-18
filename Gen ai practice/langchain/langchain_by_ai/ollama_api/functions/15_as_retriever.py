"""
15 As Retriever — OLLAMA API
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

from langchain.schema import Document  # Document class import karo

print("=== as_retriever ===")

documents = [
    Document(page_content="LangChain supports LCEL for composable chains."),
    Document(page_content="FAISS is a library for fast similarity search."),
    Document(page_content="Agents use tools to complete multi-step tasks."),
    Document(page_content="Memory stores conversation history for context."),
]

print("Retriever ek vector store ko searchable banata hai")
print()
print("Configuration options:")
print("  search_kwargs={'k': 3}  -> top 3 results retrieve karega")
print("  search_type='similarity' -> similarity search")
print("  search_type='mmr'        -> maximum marginal relevance")

print("as_retriever() -> retriever object with .get_relevant_documents(query) method")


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
#         uv run ollama_api/functions/15_as_retriever.py
# Expected Output:
#         Retriever configuration options explained
# =============================================================