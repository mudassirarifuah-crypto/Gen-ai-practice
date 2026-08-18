# ================================
# TOPIC: RecursiveCharacterTextSplitter
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.text_splitter import RecursiveCharacterTextSplitter

print("=== RecursiveCharacterTextSplitter ===")

# Text splitter — bade text ko chhote chunks mein todta hai
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=40,
    separators=["\n\n", "\n", ".", " ", ""]
)
print(f"Chunk size: {text_splitter._chunk_size}")
print(f"Chunk overlap: {text_splitter._chunk_overlap}")

# Sample text
sample_text = """LangChain is a framework for developing LLM applications.
It provides tools for prompt management, chains, memory, agents, and RAG.
The framework supports multiple LLM providers like OpenAI, Groq, and Gemini."""

# Text ko chunks mein to do
chunks = text_splitter.split_text(sample_text)
print(f"\nSample text: {len(sample_text)} chars")
print(f"Number of chunks: {len(chunks)}")
for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1} ({len(chunk)} chars): {chunk[:60]}...")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/20_recursive_text_splitter.py
# =============================================================
