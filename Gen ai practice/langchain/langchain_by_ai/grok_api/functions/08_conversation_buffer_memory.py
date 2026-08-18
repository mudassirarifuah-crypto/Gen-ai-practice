# ================================
# TOPIC: ConversationBufferMemory
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.memory import ConversationBufferMemory

# Buffer memory — saari conversation store karti hai
memory = ConversationBufferMemory()
print("=== ConversationBufferMemory ===")

# Messages add karo
memory.chat_memory.add_user_message("Hi there!")
memory.chat_memory.add_ai_message("Hello! How can I assist?")
memory.chat_memory.add_user_message("What's the weather like?")
memory.chat_memory.add_ai_message("I don't have real-time weather data.")

print("Conversation History:")
for i, msg in enumerate(memory.chat_memory.messages):
    print(f"  [{i}] {msg.type}: {msg.content}")
print(f"Total messages: {len(memory.chat_memory.messages)}")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/08_conversation_buffer_memory.py
# =============================================================
