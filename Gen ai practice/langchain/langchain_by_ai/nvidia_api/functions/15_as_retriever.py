# ================================
# TOPIC: as_retriever() Method
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_core.documents import Document  # Document class import karo

print("=== as_retriever ===")                        # Heading
print("Retriever ek vector store ko searchable banata hai")  # Concept explain

# Sample documents
docs = [                                             # Sample documents
    Document(page_content="LangChain supports LCEL for composable chains."),  # Doc 1
    Document(page_content="FAISS is a library for fast similarity search."),  # Doc 2
    Document(page_content="Agents use tools to complete multi-step tasks."),  # Doc 3
    Document(page_content="Memory stores conversation history for context."),  # Doc 4
]
print(f"Sample documents ready: {len(docs)}")        # Count print

# Configuration options
print("\nConfiguration options:")                     # Config heading
print("  search_kwargs={'k': 3}  -> top 3 results retrieve karega")  # k parameter
print("  search_type='similarity' -> similarity search")  # Similarity search
print("  search_type='mmr'        -> maximum marginal relevance")  # MMR search

print("\nas_retriever() se vector store ko retriever mein convert karte hain")  # Explain
print("Retriever ka method: .get_relevant_documents(query)")  # Method name

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/15_as_retriever.py
# =============================================================
