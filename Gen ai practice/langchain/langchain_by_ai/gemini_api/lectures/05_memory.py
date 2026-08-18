# ================================
# TOPIC: Memory Types
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # LLM object

from langchain.memory import ConversationBufferMemory  # Buffer memory import
from langchain.memory import ConversationSummaryMemory  # Summary memory import
from langchain.memory import ConversationBufferWindowMemory  # Window memory import

print("=== Memory in LangChain ===")  # Heading print karo
print("Memory se LLM past conversation yaad rakh sakta hai")  # Basic concept
print()                                # Empty line

# --- Memory Type 1: Buffer Memory ---
print("1. ConversationBufferMemory")    # Buffer memory heading
buffer_mem = ConversationBufferMemory()  # Buffer memory object banao
buffer_mem.chat_memory.add_user_message("Hi, my name is Sara")  # User message add
buffer_mem.chat_memory.add_ai_message("Hello Sara! Nice to meet you")  # AI response add
print("   Saari conversation history store karta hai")  # Hindi explanation
print("   Jaise-jaise baatien badhti hain, memory bada hota hai")  # Behavior explain
print()                                # Empty line

# --- Memory Type 2: Summary Memory ---
print("2. ConversationSummaryMemory")   # Summary memory heading
print("   LLM ka use karke conversation ko summarize karta hai")  # Explain karo
print("   Lambi conversation ko chota summary bana kar store karta hai")  # Benefit
print("   Token usage kam hota hai")    # Advantage
print()                                # Empty line

# --- Memory Type 3: Window Memory ---
print("3. ConversationBufferWindowMemory")  # Window memory heading
window_mem = ConversationBufferWindowMemory(k=2)  # Window memory with k=2
print("   Sirf last k=2 turns store karta hai")  # Window concept
print("   Purani baatien automatically delete ho jati hain")  # Behavior explain
print("   Memory aur context ke beech balance banata hai")  # Benefit
print()                                # Empty line

print("Memory use karne ka tarika:")    # Usage summary
print("chain = ConversationChain(llm=llm, memory=buffer_mem)")  # Example code

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/lectures/05_memory.py
# =============================================================
