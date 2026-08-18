# ================================
# TOPIC: Conversation Memory Test
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # LLM object

from langchain.memory import ConversationBufferMemory  # Buffer memory import

print("=== Conversation Memory Test ===")  # Heading print karo
print("Memory ko manually test karte hain bina LLM call kiye")  # Hindi explain
print()                                # Empty line

# Memory create
memory = ConversationBufferMemory()      # Buffer memory banao
print("ConversationBufferMemory created!")  # Confirmation
print()                                # Empty line

# Simulate a conversation (manual)
print("--- Adding Messages ---")        # Messages heading
memory.chat_memory.add_user_message("Hi, my name is Sara")  # Message 1
memory.chat_memory.add_ai_message("Hello Sara! How can I help you today?")  # Message 2
memory.chat_memory.add_user_message("What is my name?")  # Message 3
memory.chat_memory.add_ai_message("Your name is Sara.")  # Message 4
memory.chat_memory.add_user_message("What is Python?")  # Message 5
memory.chat_memory.add_ai_message("Python is a programming language.")  # Message 6

print(f"Total messages added: 6")       # Count
print()                                # Empty line

# Display memory contents
print("--- Memory Contents ---")        # Contents heading
for i, msg in enumerate(memory.chat_memory.messages):  # Har message
    print(f"  [{i}] {msg.type}: {msg.content}")  # Print message
print()                                # Empty line

# Memory inspection
print("--- Memory Inspection ---")     # Inspection heading
print(f"  Messages count: {len(memory.chat_memory.messages)}")  # Message count
print(f"  Buffer preview: {memory.buffer[:80]}...")  # Buffer preview
print()                                # Empty line

print("Memory kaam karta hai!")         # Success message
print("Buffer memory saari conversation store karti hai")  # Hindi summary
print("Iska use ConversationChain ke saath hota hai")  # Use case
print()                                # Empty line

print("Code: ConversationChain(llm=llm, memory=memory, verbose=True)")  # Code

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/exercises/exercise_05.py
# =============================================================
