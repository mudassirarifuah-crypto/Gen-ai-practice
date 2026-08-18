# ================================
# TOPIC: FAISS.from_documents
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.schema import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter

print("=== FAISS.from_documents ===")

documents = [
    Document(page_content="LangChain supports LCEL for composable chains."),
    Document(page_content="FAISS is a library for fast similarity search."),
    Document(page_content="Agents use tools to complete multi-step tasks."),
]
print(f"Total documents: {len(documents)}")

text_splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
print(f"Text splitter ready")

print("\nFAISS flow:")
print("Step 1: docs + embeddings -> FAISS index")
print("Step 2: index.similarity_search(query)")
print("FAISS documents ko embed karke fast search provide karta hai")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/14_faiss_from_documents.py
# =============================================================
