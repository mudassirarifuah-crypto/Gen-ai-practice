# ================================
# TOPIC: as_retriever
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.schema import Document

print("=== as_retriever ===")

documents = [
    Document(page_content="LangChain supports LCEL."),
    Document(page_content="FAISS is for similarity search."),
    Document(page_content="Agents use tools for tasks."),
]

print("Retriever vector store ko searchable banata hai")
print()
print("Options:")
print("  search_kwargs={'k': 3}  -> top 3 results")
print("  search_type='similarity' -> similarity search")
print("  search_type='mmr'        -> maximum marginal relevance")
print()
print("as_retriever() -> .get_relevant_documents(query) method deta hai")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/15_as_retriever.py
# =============================================================
