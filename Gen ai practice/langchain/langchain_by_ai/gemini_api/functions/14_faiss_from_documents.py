# ================================
# TOPIC: FAISS.from_documents - Documents + Vector Store
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # LLM object

from langchain.schema import Document   # Document class import
from langchain.text_splitter import RecursiveCharacterTextSplitter  # Text splitter import

print("=== FAISS.from_documents ===")   # Heading print karo
print("FAISS ek vector database hai jo documents ko search karta hai")  # Hindi explain
print()                                # Empty line

# Documents banayein
my_docs = [                             # Sample documents
    Document(                            # Doc 1
        page_content="LangChain supports LCEL for composing chains.",
        metadata={"topic": "chains"}
    ),
    Document(                            # Doc 2
        page_content="FAISS is a library for fast similarity search.",
        metadata={"topic": "search"}
    ),
    Document(                            # Doc 3
        page_content="Agents use tools to complete multi-step tasks.",
        metadata={"topic": "agents"}
    ),
    Document(                            # Doc 4
        page_content="Memory stores conversation history for context.",
        metadata={"topic": "memory"}
    ),
]

print(f"Total documents: {len(my_docs)}")  # Document count
for d in my_docs:                         # Print each doc
    print(f"  - [{d.metadata['topic']}] {d.page_content}")
print()                                  # Empty line

# Text splitter
splitter = RecursiveCharacterTextSplitter(  # Chunks mein todne ke liye
    chunk_size=100,                        # Chunk size
    chunk_overlap=20,                      # Overlap
)
print(f"Text splitter ready: chunk_size={splitter._chunk_size}")  # Config print
print()                                  # Empty line

print("FAISS.from_documents Flow:")      # Flow heading
print("Step 1: Documents -> Text Splitter -> Chunks")  # Step 1
print("Step 2: Chunks -> Embeddings (vector conversion)")  # Step 2
print("Step 3: FAISS index create hota hai")  # Step 3
print()                                  # Empty line

print("Query Flow:")                     # Query flow
print("  query -> vector -> FAISS.search() -> relevant chunks")  # Search process
print("  Code: faiss_index.similarity_search('query')")  # Code example

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/14_faiss_from_documents.py
# =============================================================
