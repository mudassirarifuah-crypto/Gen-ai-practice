"""
20 Recursive Text Splitter — OLLAMA API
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

from langchain.text_splitter import RecursiveCharacterTextSplitter

print("=== RecursiveCharacterTextSplitter ===")
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=40,
    length_function=len,
    separators=["\n\n", "\n", ".", " ", ""]
)
print(f"Chunk size: {text_splitter._chunk_size}")
print(f"Chunk overlap: {text_splitter._chunk_overlap}")
print(f"Separators: {text_splitter._separators}")

sample_text = '''LangChain is a framework for developing LLM applications.
It provides tools for prompt management, chains, memory, agents, and RAG.
The framework supports multiple LLM providers like OpenAI, Groq, and Gemini.
LCEL (LangChain Expression Language) enables composable pipelines using the pipe operator.
'''

chunks = text_splitter.split_text(sample_text)
print(f"Sample text length: {len(sample_text)} chars")
print(f"Number of chunks: {len(chunks)}")
for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1} ({len(chunk)} chars):")
    print(f"  {chunk[:80]}...")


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
#         uv run ollama_api/functions/20_recursive_text_splitter.py
# Expected Output:
#         Text splitter configuration and chunking demonstration
# =============================================================