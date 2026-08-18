"""
14 Faiss From Documents — OLLAMA API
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

from langchain.schema import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter

print("=== FAISS.from_documents ===")

documents = [
    Document(page_content="LangChain supports LCEL for composable chains."),
    Document(page_content="FAISS is a library for fast similarity search."),
    Document(page_content="Agents use tools to complete multi-step tasks."),
    Document(page_content="Memory stores conversation history for context."),
]

print(f"Total documents: {len(documents)}")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20,
)
print(f"Text splitter ready: {text_splitter}")

print("FAISS.from_documents flow:")
print("Step 1: docs + embeddings -> FAISS index")
print("Step 2: index.similarity_search(query)")
print("FAISS vector store documents ko embed karke fast search provide karta hai")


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
#         uv run ollama_api/functions/14_faiss_from_documents.py
# Expected Output:
#         Document preparation and FAISS vector store flow explained
# =============================================================