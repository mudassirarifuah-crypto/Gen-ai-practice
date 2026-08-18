"""
07 Rag — OLLAMA API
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

from langchain.schema import Document                     # Document class import karo
from langchain.text_splitter import RecursiveCharacterTextSplitter  # Text splitter import karo

# Sample documents banao
documents = [                                              # Documents ki list
    Document(                                              # Document 1
        page_content="LangChain supports LCEL for composable chains. LCEL ko prefer karo.",  # Content
        metadata={"source": "lecture1"}                     # Metadata
    ),
    Document(                                              # Document 2
        page_content="FAISS is a library for fast similarity search. Vector search ke liye use hota hai.",
        metadata={"source": "lecture2"}
    ),
    Document(                                              # Document 3
        page_content="Agents use tools to complete multi-step tasks. Agents autonomous hote hain.",
        metadata={"source": "lecture3"}
    ),
    Document(                                              # Document 4
        page_content="PromptTemplate dynamic prompts banane mein help karta hai.",
        metadata={"source": "lecture4"}
    ),
]

print("=== Sample Documents ===")                          # Heading
for doc in documents:                                      # Har document loop karo
    print(f"- {doc.page_content[:60]}...")                 # Content ka preview print karo
    print(f"  Source: {doc.metadata['source']}")           # Source print karo

# Text splitter (chunking ke liye)
text_splitter = RecursiveCharacterTextSplitter(            # Text splitter object
    chunk_size=100,                                        # Har chunk ka size (characters)
    chunk_overlap=20,                                      # Chunks ke beech overlap
    separators=["\n\n", "\n", ".", " "]                     # Separators in priority order
)
print(f"Text splitter ready: chunk_size={text_splitter._chunk_size}, overlap={text_splitter._chunk_overlap}")  # Splitter details

# FAISS vector store setup (conceptual)
print("\n=== RAG Pipeline Flow ===")                      # RAG flow heading
print("Step 1: Documents -> Text Splitter -> Chunks")      # Step 1
print("Step 2: Chunks -> Embeddings -> Vector Store")      # Step 2
print("Step 3: Query -> Retrieve similar chunks -> LLM -> Answer")  # Step 3
print("\nRAG pipeline ready for Q&A over documents")       # Summary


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
#         uv run ollama_api/lectures/07_rag.py
# Expected Output:
#         Sample documents, text splitter config, and RAG flow printed
# =============================================================