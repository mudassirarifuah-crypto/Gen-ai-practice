"""
16 Retrieval Qa — OLLAMA API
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

from langchain.chains import RetrievalQA  # RetrievalQA import karo

print("=== RetrievalQA ===")
print("RetrievalQA components:")
print("  1. LLM - Answer generation ke liye")
print("  2. Retriever - Relevant chunks dhundhne ke liye")
print("  3. Chain type - Processing strategy")

print("Chain Types:")
print("  - stuff       -> Saare documents ek saath LLM ko bheje")
print("  - map_reduce  -> Har document alag process, phir combine")
print("  - refine      -> Iterative refine karte jaaye")
print("  - map_rerank  -> Har document score karo, best select karo")

print("RetrievalQA.from_chain_type(llm=llm, retriever=retriever)")
print("qa_chain.run('What does FAISS do?')")
print("RAG pipelines ke liye RetrievalQA sabse common chain hai")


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
#         uv run ollama_api/functions/16_retrieval_qa.py
# Expected Output:
#         RetrievalQA structure and chain types explained
# =============================================================