# ================================
# TOPIC: RecursiveCharacterTextSplitter
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain.text_splitter import RecursiveCharacterTextSplitter  # Text splitter import

print("=== RecursiveCharacterTextSplitter ===")  # Heading print karo
print("Text splitter bade text ko chhote chunks mein todta hai")  # Hindi explain
print()                                # Empty line

# Text splitter banao
splitter = RecursiveCharacterTextSplitter(  # Splitter object create
    chunk_size=200,                      # Har chunk ka size (characters)
    chunk_overlap=40,                    # Overlap between chunks
    length_function=len,                 # Length calculate karne ka function
    separators=["\n\n", "\n", ".", " ", ""]  # Separators priority order
)

print("Configuration:")                 # Config heading
print(f"  Chunk size: {splitter._chunk_size}")  # Size print
print(f"  Chunk overlap: {splitter._chunk_overlap}")  # Overlap print
print(f"  Separators: {splitter._separators}")  # Separators print
print()                                # Empty line

# Sample text
sample = """LangChain is a framework for developing LLM applications.
It provides tools for prompt management, chains, memory, agents, and RAG.
The framework supports multiple LLM providers like OpenAI, Groq, and Gemini.
LCEL (LangChain Expression Language) enables composable pipelines.
PromptTemplate helps create dynamic prompts with variables.
Memory stores conversation history for context in chat applications."""

print("Chunking Demonstration:")        # Demo heading
print(f"Original text length: {len(sample)} chars")  # Original length
print()                                # Empty line

# Text ko chunks mein tod do
chunks = splitter.split_text(sample)    # Split karo
print(f"Total chunks created: {len(chunks)}")  # Chunks count
print()                                # Empty line

for i, chunk in enumerate(chunks):     # Har chunk print
    print(f"Chunk {i+1} ({len(chunk)} chars):")  # Chunk number + size
    print(f"  {chunk}")                 # Content print
    print()                            # Empty line

print("RecursiveTextSplitter pehle \\n\\n se todta hai, phir \\n, phir ., etc.")  # Explain

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/20_recursive_text_splitter.py
# =============================================================
