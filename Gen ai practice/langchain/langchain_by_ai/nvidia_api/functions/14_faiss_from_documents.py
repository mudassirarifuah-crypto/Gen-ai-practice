# ================================
# TOPIC: FAISS.from_documents
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_nvidia_ai_endpoints import ChatNVIDIA  # NVIDIA API ka client
llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # LLM object

from langchain_core.documents import Document  # Document class import
from langchain_text_splitters import RecursiveCharacterTextSplitter  # Text splitter import

print("=== FAISS.from_documents ===")                # Heading

# Sample documents banao
docs = [                                             # Documents ki list
    Document(page_content="LangChain supports LCEL for composable chains."),  # Doc 1
    Document(page_content="FAISS is a library for fast similarity search."),  # Doc 2
    Document(page_content="Agents use tools to complete multi-step tasks."),  # Doc 3
    Document(page_content="Memory stores conversation history for context."),  # Doc 4
]
print(f"Total documents: {len(docs)}")               # Document count

# Text splitter banao
splitter = RecursiveCharacterTextSplitter(            # Text splitter object
    chunk_size=100,                                   # Chunk size
    chunk_overlap=20,                                 # Overlap
)
print(f"Text splitter ready: chunk_size=100, overlap=20")  # Splitter details

# FAISS flow explain karo
print("\nFAISS.from_documents flow:")                 # Flow heading
print("Step 1: docs + embeddings -> FAISS index")    # Step 1
print("Step 2: index.similarity_search(query)")      # Step 2
print("FAISS vector store documents ko embed karke fast search provide karta hai")  # Explain

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/14_faiss_from_documents.py
# =============================================================
