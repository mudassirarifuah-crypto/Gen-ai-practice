# ================================
# TOPIC: ConversationSummaryMemory
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_nvidia_ai_endpoints import ChatNVIDIA  # NVIDIA API ka client
llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # LLM object

from langchain_classic.memory import ConversationSummaryMemory  # Summary memory import

print("=== ConversationSummaryMemory ===")           # Heading
print("Summary memory LLM ka use karke conversations ko compress karta hai")  # Explain

# Benefits explain karo
print("\nBenefits:")                                 # Benefits heading
print("  1. Kam token use hota hai — economical")    # Benefit 1
print("  2. Lambi conversations mein bhi context preserve hota hai")  # Benefit 2
print("  3. Token limits exceed nahi hoti")          # Benefit 3

# Example scenario
print("\nExample scenario:")                         # Scenario heading
print("  50-turn conversation -> Summary Memory -> 1 paragraph summary")  # Summary behavior
print("  Buffer Memory -> 50 messages (high token cost)")  # Buffer comparison
print("  Summary Memory -> 1 summary (low token cost)")  # Summary advantage

print("\nBest for: extended chat sessions with limited context windows")  # Use case

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/09_conversation_summary_memory.py
# =============================================================
