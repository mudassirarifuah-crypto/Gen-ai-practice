# ================================
# TOPIC: ConversationSummaryMemory
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.memory import ConversationSummaryMemory

print("=== ConversationSummaryMemory ===")
print("Summary memory LLM ka use karke baat ko chhota karta hai")
print()
print("Fayde:")
print("  1. Kam token use hota hai")
print("  2. Lambi conversation mein bhi context rehta hai")
print("  3. Token limit exceed nahi hoti")
print()
print("Example:")
print("  50-turn conversation -> 1 paragraph summary")
print("  Buffer Memory -> 50 messages (mehenga)")
print("  Summary Memory -> 1 summary (sasta)")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/09_conversation_summary_memory.py
# =============================================================
