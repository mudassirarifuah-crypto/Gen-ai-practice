# ================================
# TOPIC: ChatPromptTemplate
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain.prompts import ChatPromptTemplate  # ChatPromptTemplate class import karo

print("=== ChatPromptTemplate ===")   # Heading print karo
print("ChatPromptTemplate multi-role messages banane ke liye hai")  # Explain karo
print()                                # Empty line

# ChatPromptTemplate with system + human messages
chat_prompt = ChatPromptTemplate.from_messages([  # Messages array se prompt banao
    ("system", "You are a helpful Python tutor."),  # System message - AI ka role
    ("human", "{question}")              # Human message - user ka question
])

messages = chat_prompt.format_messages(  # Messages generate karo
    question="What is a decorator?"     # question variable ki value do
)

print("Generated Messages:")            # Output heading
for msg in messages:                    # Har message loop karo
    print(f"  Role: {msg.type}")        # Message ka type (system/human) dikhao
    print(f"  Content: {msg.content}")  # Message ka content dikhao
    print("-" * 40)                     # Separator line

print()                                 # Empty line
print("ChatPromptTemplate ka use:")     # Use cases explain
print("- System message se AI ka role define karte hain")  # Use case 1
print("- Human message se user input dete hain")  # Use case 2
print("- Multiple messages ek saath chain kar sakte hain")  # Use case 3

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/lectures/03_chat_prompt_template.py
# =============================================================
