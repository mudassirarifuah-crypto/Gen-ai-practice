# ================================
# TOPIC: RecursiveCharacterTextSplitter
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_text_splitters import RecursiveCharacterTextSplitter  # Text splitter import

print("=== RecursiveCharacterTextSplitter ===")      # Heading

# Text splitter banao
splitter = RecursiveCharacterTextSplitter(            # Splitter object
    chunk_size=200,                                   # Har chunk ka size
    chunk_overlap=40,                                 # Chunks ke beech overlap
    length_function=len,                              # Length function
    separators=["\n\n", "\n", ".", " ", ""]           # Separators by priority
)
print(f"Chunk size: {splitter._chunk_size}")          # Size print
print(f"Chunk overlap: {splitter._chunk_overlap}")    # Overlap print
print(f"Separators: {splitter._separators}")          # Separators print

# Sample text split karo
sample = '''LangChain is a framework for developing LLM applications.
It provides tools for prompt management, chains, memory, agents, and RAG.
The framework supports multiple LLM providers like OpenAI, Groq, and Gemini.
LCEL (LangChain Expression Language) enables composable pipelines using the pipe operator.'''

chunks = splitter.split_text(sample)                  # Text ko chunks mein tod do
print(f"\nSample text length: {len(sample)} chars")   # Original length
print(f"Number of chunks: {len(chunks)}")             # Chunks count
for i, chunk in enumerate(chunks):                    # Har chunk print karo
    print(f"Chunk {i+1} ({len(chunk)} chars):")       # Chunk number and size
    print(f"  {chunk[:80]}...")                       # Content preview

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/20_recursive_text_splitter.py
# =============================================================
