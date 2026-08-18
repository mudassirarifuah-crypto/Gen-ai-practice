# ================================
# TOPIC: ConversationBufferWindowMemory (k=2)
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # LLM object

from langchain.memory import ConversationBufferWindowMemory  # Window memory import

print("=== ConversationBufferWindowMemory ===")  # Heading print karo
print()                                # Empty line

# Window memory with k=2 (sirf last 2 turns store honge)
window = ConversationBufferWindowMemory(k=2)  # Window memory banao
print(f"Window size (k): {window.k}")   # Window size print
print("Sirf last 2 turns (4 messages) store honge")  # Hindi explain
print()                                # Empty line

# Add multiple messages (more than k)
conversation = [                       # Sample conversation array
    ("user", "Hello"),                  # Message 1
    ("ai", "Hi there!"),                # Message 2
    ("user", "How are you?"),           # Message 3
    ("ai", "I'm doing great!"),         # Message 4
    ("user", "What's Python?"),         # Message 5
    ("ai", "Python is a programming language."),  # Message 6
]

for role, content in conversation:      # Saare messages add karo
    if role == "user":                  # User message check
        window.chat_memory.add_user_message(content)  # User message add
    else:                               # AI message
        window.chat_memory.add_ai_message(content)  # AI message add

print(f"Total messages added: {len(conversation)}")  # Total added
print(f"Messages stored in memory: {len(window.chat_memory.messages)}")  # Stored count
print()                                # Empty line

print("Stored Messages:")               # Stored messages heading
for i, msg in enumerate(window.chat_memory.messages):  # Print stored messages
    print(f"  [{i}] {msg.type}: {msg.content}")
print()                                # Empty line

print("Window memory k=2 rakhne se:")   # Summary
print("  - Purani messages auto-delete")  # Effect 1
print("  - Memory usage controlled")     # Effect 2
print("  - Recent context preserve hota hai")  # Effect 3

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/10_conversation_window_memory.py
# =============================================================
