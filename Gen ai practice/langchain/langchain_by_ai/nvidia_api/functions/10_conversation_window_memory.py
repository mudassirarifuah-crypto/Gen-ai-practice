# ================================
# TOPIC: ConversationBufferWindowMemory (k=2)
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_nvidia_ai_endpoints import ChatNVIDIA  # NVIDIA API ka client
llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # LLM object

from langchain_classic.memory import ConversationBufferWindowMemory  # Window memory import

# Window memory with k=2 (sirf last 2 turns store karega)
memory = ConversationBufferWindowMemory(k=2)        # k=2 means 2 conversations
print("=== ConversationBufferWindowMemory ===")     # Heading
print(f"Window size (k): {memory.k}")               # k value print

# Multiple messages add karo
pairs = [                                            # Conversation pairs
    ("user", "Hello"),                               # Turn 1
    ("ai", "Hi there!"),                             # Turn 1 reply
    ("user", "How are you?"),                        # Turn 2
    ("ai", "I'm doing great!"),                      # Turn 2 reply
    ("user", "What's Python?"),                      # Turn 3
    ("ai", "Python is a programming language."),     # Turn 3 reply
]

for role, content in pairs:                          # Har pair add karo
    if role == "user":                               # User message
        memory.chat_memory.add_user_message(content) # Add user msg
    else:                                            # AI message
        memory.chat_memory.add_ai_message(content)   # Add AI msg

print(f"Total messages added: {len(pairs)}")         # Total added
print(f"Messages stored in memory: {len(memory.chat_memory.messages)}")  # Stored count
print("Window memory sirf last k turns store karta hai")  # Behavior explain
print("Yeh memory aur context ke beech balance banata hai")  # Benefit

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/10_conversation_window_memory.py
# =============================================================
