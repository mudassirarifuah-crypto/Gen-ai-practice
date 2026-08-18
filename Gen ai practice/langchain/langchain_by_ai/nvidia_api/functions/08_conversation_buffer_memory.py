# ================================
# TOPIC: ConversationBufferMemory
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_nvidia_ai_endpoints import ChatNVIDIA  # NVIDIA API ka client
llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # LLM object

from langchain_classic.memory import ConversationBufferMemory  # Buffer memory import

# Buffer memory create karo
memory = ConversationBufferMemory()                 # Memory object banao
print("=== ConversationBufferMemory ===")           # Heading

# Messages add karo
memory.chat_memory.add_user_message("Hi there!")    # User message 1
memory.chat_memory.add_ai_message("Hello! How can I assist?")  # AI message 1
memory.chat_memory.add_user_message("What's the weather like?")  # User message 2
memory.chat_memory.add_ai_message("I don't have real-time weather data.")  # AI message 2

# Saari history print karo
print("Conversation History:")                      # History heading
for i, msg in enumerate(memory.chat_memory.messages):  # Har message loop
    print(f"  [{i}] {msg.type}: {msg.content}")     # Type + content

print(f"\nTotal messages: {len(memory.chat_memory.messages)}")  # Total count
print("Yeh saari conversation history store karta hai — unlimited")  # Feature
print("Con: token zyada lagte hain lambi conversations mein")  # Drawback

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/08_conversation_buffer_memory.py
# =============================================================
