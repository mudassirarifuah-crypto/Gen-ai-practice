# ================================
# TOPIC: as_retriever - Retriever Concept
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain.schema import Document   # Document class import

print("=== as_retriever ===")          # Heading print karo
print("Retriever ek vector store ko searchable banata hai")  # Hindi explain
print()                                # Empty line

print("Kyun need hai retriever ki?")   # Need explain
print("  - FAISS index mein documents hain")  # Problem context
print("  - Hume user query ke liye relevant docs chahiye")  # Need
print("  - Retriever yeh kaam karta hai")  # Solution
print()                                # Empty line

# Sample documents
docs = [                               # Sample docs
    Document(page_content="LangChain supports LCEL for chains."),
    Document(page_content="FAISS is a library for similarity search."),
    Document(page_content="Agents use tools to complete tasks."),
    Document(page_content="Memory stores conversation history."),
]

print(f"Sample documents: {len(docs)}")  # Count print
print()                                # Empty line

print("as_retriever() Configuration:") # Config heading
print("  search_kwargs={'k': 3}  -> top 3 results")  # K value
print("  search_type='similarity' -> similarity based search")  # Search type
print("  search_type='mmr'        -> maximum marginal relevance")  # MMR type
print()                                # Empty line

print("Usage Pattern:")                # Usage heading
print("  vectorstore = FAISS.from_documents(docs, embeddings)")  # Step 1
print("  retriever = vectorstore.as_retriever(search_kwargs={'k': 2})")  # Step 2
print("  results = retriever.get_relevant_documents('query')")  # Step 3
print()                                # Empty line

print("Retriever RAG pipelines mein important role play karta hai")  # Hindi summary

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/15_as_retriever.py
# =============================================================
