# ================================
# TOPIC: Introduction to LangChain
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

# LangChain ek framework hai jo LLM apps banane mein madad karta hai
print("LangChain Learning Mentor - Introduction")  # Title print karo
print("=" * 50)                                    # Separator line print karo
print("LangChain ek open-source framework hai")     # Framework ka description
print("jo LLM-based applications banane mein use hota hai")  # Use case
print("=" * 50)                                    # Separator line

# 5 key features print karte hain
print("Key Features:")                             # Features ka heading
print("1. Prompt Templates - Dynamic prompts banayein")  # Feature 1
print("2. Chains - Multi-step pipelines banayein")       # Feature 2
print("3. Memory - Conversation history store karein")   # Feature 3
print("4. Agents - Autonomous decision making")          # Feature 4
print("5. RAG - Retrieval-Augmented Generation")         # Feature 5

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/lectures/01_introduction.py
# =============================================================
