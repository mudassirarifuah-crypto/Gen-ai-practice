# ================================
# TOPIC: ConversationBufferWindowMemory
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.memory import ConversationBufferWindowMemory

# Window memory — sirf last 2 baatein yaad rakhta hai
window_memory = ConversationBufferWindowMemory(k=2)
print("=== ConversationBufferWindowMemory ===")
print(f"Window size (k): {window_memory.k}")

# Messages add karo
messages = [
    ("user", "Hello"),
    ("ai", "Hi there!"),
    ("user", "How are you?"),
    ("ai", "I'm doing great!"),
    ("user", "What's Python?"),
    ("ai", "Python is a programming language."),
]
for role, content in messages:
    if role == "user":
        window_memory.chat_memory.add_user_message(content)
    else:
        window_memory.chat_memory.add_ai_message(content)

print(f"Total added: {len(messages)}")
print(f"Stored in memory: {len(window_memory.chat_memory.messages)}")
print("Sirf last k turns store hote hain — baaki bhool jata hai")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/10_conversation_window_memory.py
# =============================================================
