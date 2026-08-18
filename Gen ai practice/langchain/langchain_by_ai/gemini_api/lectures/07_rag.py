# ================================
# TOPIC: RAG (Retrieval-Augmented Generation)
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # LLM object

from langchain.schema import Document   # Document class import karo
from langchain.text_splitter import RecursiveCharacterTextSplitter  # Text splitter import

print("=== RAG (Retrieval-Augmented Generation) ===")  # Heading print karo
print("RAG = Search + Generate")        # RAG ka basic definition
print("Pehle relevant documents search, phir LLM se answer generate")  # Process explain
print()                                # Empty line

# --- Sample Documents ---
print("--- Step 1: Documents Create ---")  # Step 1 heading
docs = [                                # Documents ki list banao
    Document(                            # Document 1
        page_content="LangChain supports LCEL for composable chains.",
        metadata={"source": "lecture1"}
    ),
    Document(                            # Document 2
        page_content="FAISS is a library for fast similarity search.",
        metadata={"source": "lecture2"}
    ),
    Document(                            # Document 3
        page_content="Agents use tools to complete multi-step tasks.",
        metadata={"source": "lecture3"}
    ),
    Document(                            # Document 4
        page_content="Memory stores conversation history for context.",
        metadata={"source": "lecture4"}
    ),
]

print(f"Total documents: {len(docs)}")   # Document count print karo
for d in docs:                           # Har document loop karo
    print(f"  - {d.page_content}")        # Document content print karo
print()                                  # Empty line

# --- Text Splitter ---
print("--- Step 2: Text Splitter (Chunking) ---")  # Step 2 heading
splitter = RecursiveCharacterTextSplitter(  # Text splitter object banao
    chunk_size=100,                       # Har chunk ka size (characters)
    chunk_overlap=20,                     # Chunks ke beech overlap
    separators=["\n\n", "\n", ".", " "]   # Separators in priority order
)
print(f"Chunk size: {splitter._chunk_size}")  # Chunk size print karo
print(f"Chunk overlap: {splitter._chunk_overlap}")  # Overlap print karo
print()                                  # Empty line

# --- RAG Flow ---
print("--- Complete RAG Flow ---")       # Complete flow heading
print("Step 1: Documents -> Text Splitter -> Chunks")  # Step 1
print("Step 2: Chunks -> Embeddings -> Vector Store (FAISS)")  # Step 2
print("Step 3: User Query -> Retrieve Chunks -> LLM -> Answer")  # Step 3
print()                                  # Empty line

print("RAG ka fayda: LLM ko sirf relevant context deta hai")  # Hindi benefit
print("Isse answers accurate aur fact-based hote hain")  # Quality improvement

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/lectures/07_rag.py
# =============================================================
