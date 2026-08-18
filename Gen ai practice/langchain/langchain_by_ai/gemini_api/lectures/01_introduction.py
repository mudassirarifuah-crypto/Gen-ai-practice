# ================================
# TOPIC: LangChain Introduction
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

print("=== LangChain Introduction ===")  # Heading print karo
print("LangChain ek open-source framework hai")  # Framework ka basic description
print("jo LLM-based applications banane mein madad karta hai")  # Use case batayein
print()                                  # Empty line

print("5 Key Features of LangChain:")   # Features ka heading
print("1. Prompt Templates - Dynamic prompts banayein")  # Feature 1
print("2. Chains - Multi-step pipelines banayein")  # Feature 2
print("3. Memory - Conversation history store karein")  # Feature 3
print("4. Agents - Autonomous decision making")  # Feature 4
print("5. RAG - Retrieval-Augmented Generation")  # Feature 5
print()                                  # Empty line

print("LangChain multiple LLM providers support karta hai:")  # Providers ka intro
print("- OpenAI (GPT models)")           # OpenAI support
print("- Google (Gemini models)")        # Gemini support
print("- Anthropic (Claude models)")     # Anthropic support
print("- And many more...")              # Aur bhi providers

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/lectures/01_introduction.py
# =============================================================
