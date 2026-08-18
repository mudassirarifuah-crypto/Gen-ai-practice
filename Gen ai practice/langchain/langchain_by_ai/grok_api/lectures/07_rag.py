# ================================
# TOPIC: RAG (Retrieval-Augmented Generation)
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

# RAG kya hai?
# RAG = Retrieve + Generate
# Pehle relevant documents dhundho, phir unke basis par answer do
# Jaise: pehle kitaab mein dekho, phir jawab do

import os                              # OS module — environment variables ke liye
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_groq import ChatGroq    # Groq API ka client
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.schema import Document                     # Document class
from langchain.text_splitter import RecursiveCharacterTextSplitter  # Text ko chunks mein todna

# Sample documents banao (jaise kisi book ke pages)
documents = [
    Document(
        page_content="LangChain supports LCEL for composable chains.",
        metadata={"source": "lecture1"}
    ),
    Document(
        page_content="FAISS is a library for fast similarity search.",
        metadata={"source": "lecture2"}
    ),
    Document(
        page_content="Agents use tools to complete multi-step tasks.",
        metadata={"source": "lecture3"}
    ),
]

print("=== Sample Documents ===")
for doc in documents:
    print(f"- {doc.page_content}")
    print(f"  Source: {doc.metadata['source']}")

# Text splitter — bade text ko chhote chunks mein todta hai
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,                    # Har chunk kitne characters ka
    chunk_overlap=20,                  # Chunks ke beech kitna overlap
)
print(f"\nText splitter: chunk_size=100, overlap=20")

# RAG Pipeline (concept)
print("\n=== RAG Pipeline ===")
print("Step 1: Documents → Text Splitter → Chunks")
print("Step 2: Chunks → Embeddings → Vector Store (FAISS)")
print("Step 3: Query → Retrieve similar chunks → LLM → Answer")

# =============================================================
# HOW TO RUN
# =============================================================
# Step 1: cd langchain_by_ai
# Step 2: uv pip install -r requirements.txt
# Step 3: GROQ_API_KEY apni .env file mein daalo
# Step 4: uv run grok_api/lectures/07_rag.py
# Expected Output: Sample documents aur RAG flow print hoga
# =============================================================
