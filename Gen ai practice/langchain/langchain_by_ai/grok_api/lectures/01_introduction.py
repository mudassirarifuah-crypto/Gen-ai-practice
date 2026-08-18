# ================================
# TOPIC: LangChain Introduction
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

# Yeh file sirf concept samjhane ke liye hai — LLM call nahi karega

import os                              # OS module — environment variables ke liye
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

# LangChain kya hai?
# LangChain ek framework hai jo LLM (Large Language Model) ke saath kaam karta hai
print("LangChain Learning Mentor - Introduction")  # Program ka naam print karo
print("=" * 40)                                    # Line draw karo (40 columns)

# LangChain ke 5 main features
print("LangChain kya hai?")                        # Question
print("Ek framework jo LLM applications banane mein madad karta hai")
print()
print("Key Features:")                             # Features ki heading
print("1. Prompt Templates — dynamic prompts banane ke liye")
print("2. Chains — multi-step pipelines banane ke liye")
print("3. Memory — conversation history store karne ke liye")
print("4. Agents — autonomous decision making ke liye")
print("5. RAG — Retrieval-Augmented Generation ke liye")

# Aane wale lectures mein hum yeh sab detail mein padhenge

# =============================================================
# HOW TO RUN
# =============================================================
# Step 1: cd langchain_by_ai
# Step 2: uv pip install -r requirements.txt
# Step 3: GROQ_API_KEY apni .env file mein daalo
# Step 4: uv run grok_api/lectures/01_introduction.py
# Expected Output: Features list ke saath introduction print hoga
# =============================================================
