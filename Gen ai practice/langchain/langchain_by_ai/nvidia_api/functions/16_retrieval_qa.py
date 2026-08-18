# ================================
# TOPIC: RetrievalQA Chain
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_nvidia_ai_endpoints import ChatNVIDIA  # NVIDIA API ka client
llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # LLM object

from langchain_classic.chains import RetrievalQA  # RetrievalQA import karo

print("=== RetrievalQA ===")                        # Heading
print("RetrievalQA components:")                     # Components heading
print("  1. LLM — Answer generation ke liye")        # Component 1
print("  2. Retriever — Relevant chunks dhundhne ke liye")  # Component 2
print("  3. Chain type — Processing strategy")       # Component 3

# Chain types explain karo
print("\nChain Types:")                              # Chain types heading
print("  - stuff       -> Saare documents ek saath LLM ko bheje")  # Stuff
print("  - map_reduce  -> Har document alag process, phir combine")  # Map reduce
print("  - refine      -> Iterative refine karte jaaye")  # Refine
print("  - map_rerank  -> Har document score karo, best select karo")  # Map rerank

print("\nUsage:")                                    # Usage heading
print("  qa = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)")  # Code
print("  qa.run('What does FAISS do?')")             # Method call

print("\nRAG pipelines ke liye RetrievalQA sabse common chain hai")  # Summary

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/16_retrieval_qa.py
# =============================================================
