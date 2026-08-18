# ================================
# TOPIC: RAG (Retrieval-Augmented Generation)
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_nvidia_ai_endpoints import ChatNVIDIA  # NVIDIA API ka client
llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # LLM object

from langchain_core.documents import Document  # Document class import karo
from langchain_text_splitters import RecursiveCharacterTextSplitter  # Text splitter import karo

# Sample documents banao
docs = [                                               # Documents ki list
    Document(page_content="LangChain supports LCEL for composable chains.", metadata={"source": "doc1"}),  # Doc 1
    Document(page_content="FAISS is a library for fast similarity search.", metadata={"source": "doc2"}),  # Doc 2
    Document(page_content="Agents use tools to complete multi-step tasks.", metadata={"source": "doc3"}),  # Doc 3
    Document(page_content="PromptTemplate dynamic prompts banane mein help karta hai.", metadata={"source": "doc4"}),  # Doc 4
]

print("=== Sample Documents ===")                      # Heading
for d in docs:                                         # Har document print karo
    print(f"- {d.page_content[:50]}... | Source: {d.metadata['source']}")  # Content + source

# Text splitter — chunking ke liye
splitter = RecursiveCharacterTextSplitter(              # Text splitter banao
    chunk_size=100,                                     # Har chunk ka size
    chunk_overlap=20,                                   # Chunks ke beech overlap
    separators=["\n\n", "\n", ".", " "]                 # Separators by priority
)
print(f"\nText splitter ready: chunk_size=100, overlap=20")  # Splitter details

# RAG flow explain karo
print("\n=== RAG Pipeline Flow ===")                   # RAG flow heading
print("Step 1: Documents -> Text Splitter -> Chunks")   # Step 1
print("Step 2: Chunks -> Embeddings -> Vector Store")   # Step 2
print("Step 3: Query -> Retrieve chunks -> LLM -> Answer")  # Step 3

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/lectures/07_rag.py
# =============================================================
