# ================================
# TOPIC: Exercise — Conversation Memory
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain

print("=== Conversation Memory Exercise ===")

# Buffer memory create karo
memory = ConversationBufferMemory()
print("ConversationBufferMemory created!")

# Manual memory test
print("Manual memory test:")
memory.chat_memory.add_user_message("Hi, my name is Sara")
memory.chat_memory.add_ai_message("Hello Sara! How can I help you today?")
memory.chat_memory.add_user_message("What is my name?")
memory.chat_memory.add_ai_message("Your name is Sara.")

print(f"Total messages: {len(memory.chat_memory.messages)}")
print("Conversation History:")
for i, msg in enumerate(memory.chat_memory.messages):
    print(f"  [{i}] {msg.type}: {msg.content}")

print(f"Buffer: {memory.buffer}")
print("ConversationChain(llm=llm, memory=memory, verbose=True)")
print("Chatbot memory system ready for multi-turn conversations!")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/exercises/exercise_05.py
# =============================================================
