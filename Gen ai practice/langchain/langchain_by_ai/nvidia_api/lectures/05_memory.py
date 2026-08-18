# ================================
# TOPIC: Memory Types
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_nvidia_ai_endpoints import ChatNVIDIA  # NVIDIA API ka client
llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # LLM object

from langchain_classic.memory import ConversationBufferMemory  # Buffer memory import
from langchain_classic.memory import ConversationSummaryMemory  # Summary memory import
from langchain_classic.memory import ConversationBufferWindowMemory  # Window memory import

print("=== 1. ConversationBufferMemory ===")        # Buffer memory section
buffer = ConversationBufferMemory()                  # Buffer memory banao
buffer.chat_memory.add_user_message("Hi, my name is Sara")  # User message add
buffer.chat_memory.add_ai_message("Hello Sara!")     # AI message add
print(f"Saari conversation store karta hai: {len(buffer.chat_memory.messages)} messages")  # Count
print("Yeh unlimited history rakhta hai — token zyada lagte hain")  # Drawback

print("\n=== 2. ConversationSummaryMemory ===")      # Summary memory section
summary = ConversationSummaryMemory(llm=llm)          # Summary memory (LLM ke saath)
print("Summary memory conversation ko compress karta hai")  # Explain
print("Isse token usage kam hota hai")                # Benefit

print("\n=== 3. ConversationBufferWindowMemory ===")  # Window memory section
window = ConversationBufferWindowMemory(k=2)          # Window memory sirf 2 turns
print(f"Window memory k={window.k} — sirf last 2 turns store karta hai")  # Explain
print("Yeh memory aur context ke beech balance banata hai")  # Benefit

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/lectures/05_memory.py
# =============================================================
