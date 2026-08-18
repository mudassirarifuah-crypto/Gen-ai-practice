# ================================
# TOPIC: ConversationBufferMemory with Messages
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # LLM object

from langchain.memory import ConversationBufferMemory  # Buffer memory import

print("=== ConversationBufferMemory ===")  # Heading print karo
print("Buffer memory saari conversation history store karta hai")  # Hindi explain
print()                                # Empty line

# Memory object banao
memory = ConversationBufferMemory()     # Memory object create

# Messages add karo (simulating a conversation)
memory.chat_memory.add_user_message("Hi there!")  # User message 1
memory.chat_memory.add_ai_message("Hello! How can I assist you?")  # AI response 1
memory.chat_memory.add_user_message("What is Python?")  # User message 2
memory.chat_memory.add_ai_message("Python is a programming language.")  # AI response 2
memory.chat_memory.add_user_message("What is my name?")  # User message 3
memory.chat_memory.add_ai_message("You didn't tell me your name yet.")  # AI response 3

# Show all stored messages
print("Conversation History:")          # History heading
for i, msg in enumerate(memory.chat_memory.messages):  # Har message loop
    print(f"  [{i}] {msg.type}: {msg.content}")  # Message print karo

print(f"\nTotal messages stored: {len(memory.chat_memory.messages)}")  # Count
print(f"Memory buffer: {memory.buffer[:60]}...")  # Buffer preview
print()                                # Empty line

print("Buffer memory sab kuch yaad rakhta hai")  # Hindi tip
print("Lambi conversations mein token cost high ho sakti hai")  # Warning

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/08_conversation_buffer_memory.py
# =============================================================
