# ================================
# TOPIC: Memory
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

# Memory kya hai?
# Jab aap LLM se baat karte ho to woh pichli baat nahi yaad rakhta
# Memory use karo to woh yaad rakhega — jaise koi dost baat kare

import os                              # OS module — environment variables ke liye
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_groq import ChatGroq    # Groq API ka client
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.memory import ConversationBufferMemory       # Saari baat yaad rakhega
from langchain.memory import ConversationSummaryMemory      # Summarize karke yaad rakhega
from langchain.memory import ConversationBufferWindowMemory # Sirf last kuch baatein yaad rakhega

# Type 1: Buffer Memory — saari baat yaad rakhta hai
print("=== ConversationBufferMemory ===")
buffer_memory = ConversationBufferMemory()
buffer_memory.chat_memory.add_user_message("Hi, my name is Sara")
buffer_memory.chat_memory.add_ai_message("Hello Sara! Nice to meet you")
print("Memory after 1 exchange:")
print(buffer_memory.chat_memory.messages)
print(f"Total messages: {len(buffer_memory.chat_memory.messages)}")

# Type 2: Summary Memory — chhoti summary bana leta hai (token bachata hai)
print("\n=== ConversationSummaryMemory ===")
print("Yeh LLM ka use karke baat ko summarize karta hai")
print("Fayda: kam token use hote hain")

# Type 3: Window Memory — sirf last k turns yaad rakhta hai
print("\n=== ConversationBufferWindowMemory ===")
window_memory = ConversationBufferWindowMemory(k=2)  # Sirf 2 baatein yaad rakhega
print("Window size (k): 2")
print("Sirf last 2 turns store honge — baaki bhool jayega")

# =============================================================
# HOW TO RUN
# =============================================================
# Step 1: cd langchain_by_ai
# Step 2: uv pip install -r requirements.txt
# Step 3: GROQ_API_KEY apni .env file mein daalo
# Step 4: uv run grok_api/lectures/05_memory.py
# Expected Output: 3 memory types ka explanation print hoga
# =============================================================
