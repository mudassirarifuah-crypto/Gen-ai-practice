# ================================
# TOPIC: RetrievalQA Chain Types
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # LLM object

from langchain.chains import RetrievalQA  # RetrievalQA import

print("=== RetrievalQA ===")           # Heading print karo
print("RetrievalQA RAG pipeline banane ka sabse easy tarika hai")  # Hindi explain
print()                                # Empty line

print("Components:")                   # Components heading
print("  1. LLM - Answer generate karne ke liye")  # Component 1
print("  2. Retriever - Relevant chunks dhundhne ke liye")  # Component 2
print("  3. Chain Type - Processing strategy")  # Component 3
print()                                # Empty line

print("Chain Types (4 types):")        # Chain types heading
print()                                # Empty line

print("  1. stuff (sabse common):")    # Stuff chain
print("     - Saare documents ek saath LLM ko bheje")  # Explain
print("     - Simple aur fast, lekin token limit mein aa sakta hai")  # Pros/Cons
print()                                # Empty line

print("  2. map_reduce:")              # Map reduce chain
print("     - Har document alag process karo")  # Step 1
print("     - Phir saare results combine karo")  # Step 2
print("     - Lambi documents ke liye best")  # Use case
print()                                # Empty line

print("  3. refine:")                  # Refine chain
print("     - Ek ek document process karo")  # Step 1
print("     - Har step mein answer refine karte jao")  # Step 2
print()                                # Empty line

print("  4. map_rerank:")              # Map rerank chain
print("     - Har document ka score calculate karo")  # Step 1
print("     - Sabse high score wala answer select karo")  # Step 2
print()                                # Empty line

print("Usage: RetrievalQA.from_chain_type(llm=llm, retriever=retriever)")  # Code
print("stuff type sabse common hai beginners ke liye")  # Recommendation

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/16_retrieval_qa.py
# =============================================================
