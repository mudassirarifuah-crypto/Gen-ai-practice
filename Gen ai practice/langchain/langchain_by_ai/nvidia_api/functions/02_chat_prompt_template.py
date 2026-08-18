# ================================
# TOPIC: ChatPromptTemplate — from_messages & from_template
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_core.prompts import ChatPromptTemplate  # ChatPromptTemplate import karo

# Method 1: from_messages se prompt banao
chat = ChatPromptTemplate.from_messages([          # Messages array se prompt banao
    ("system", "You are a helpful assistant."),    # System message — AI ka role
    ("human", "{question}")                        # Human message — user ka input
])
print("=== from_messages ===")                     # Heading
msgs = chat.format_messages(question="What is LangChain?")  # Messages format karo
for m in msgs:                                     # Har message print karo
    print(f"  [{m.type}] {m.content}")             # Role aur content

# Method 2: from_template shortcut
simple = ChatPromptTemplate.from_template(         # Simple string se prompt banao
    "Tell me about {topic}"                        # Template string
)
print("\n=== from_template ===")                   # Heading
print(f"Script created from: {simple}")            # Prompt print karo
print("from_template ek shortcut hai — jab sirf human message ho")  # Explain

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/02_chat_prompt_template.py
# =============================================================
