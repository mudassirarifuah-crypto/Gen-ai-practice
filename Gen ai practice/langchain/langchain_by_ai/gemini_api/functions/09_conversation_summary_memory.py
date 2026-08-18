# ================================
# TOPIC: ConversationSummaryMemory
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # LLM object

from langchain.memory import ConversationSummaryMemory  # Summary memory import

print("=== ConversationSummaryMemory ===")  # Heading print karo
print()                                # Empty line

print("Summary memory kaam kya karta hai:")  # Introduction
print("  - LLM ka use karke conversation ko summarize karta hai")  # Explain
print("  - Poori history nahi, sirf summary store karta hai")  # Key point
print()                                # Empty line

print("Fayde (Benefits):")             # Benefits heading
print("  1. Token usage kam hota hai")  # Benefit 1
print("  2. Lambi conversations mein bhi context preserve hota hai")  # Benefit 2
print("  3. Token limits exceed nahi hoti")  # Benefit 3
print()                                # Empty line

print("Nuksan (Disadvantages):")       # Disadvantages
print("  1. LLM call extra lagta hai summary banane ke liye")  # Disadvantage
print("  2. Summary mein kuch details lost ho sakti hain")  # Disadvantage
print()                                # Empty line

print("Example Scenario:")             # Example
print("  50-turn conversation:")       # Scenario
print("  Buffer Memory -> 50 messages (high token cost)")  # Buffer approach
print("  Summary Memory -> 1 summary (low token cost)")  # Summary approach
print()                                # Empty line

print("Best for: extended chat sessions with limited context windows")  # Use case
print("Code: ConversationSummaryMemory(llm=llm)")  # Code pattern

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/09_conversation_summary_memory.py
# =============================================================
