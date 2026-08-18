# ================================
# TOPIC: ChatPromptTemplate - from_messages & from_template
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain.prompts import ChatPromptTemplate  # ChatPromptTemplate import

print("=== ChatPromptTemplate ===")    # Heading print karo
print()                                # Empty line

# --- from_messages ---
print("--- from_messages() ---")       # Method 1 heading
cp1 = ChatPromptTemplate.from_messages([  # Messages array se prompt banao
    ("system", "You are a helpful assistant."),  # System role
    ("human", "{question}")              # Human message with variable
])

msgs1 = cp1.format_messages(question="What is LangChain?")  # Messages format karo
print("Generated Messages:")            # Output heading
for m in msgs1:                         # Har message loop karo
    print(f"  [{m.type}] {m.content}")  # Role aur content print karo
print()                                 # Empty line

# --- from_template ---
print("--- from_template() ---")        # Method 2 heading
cp2 = ChatPromptTemplate.from_template(   # Simple template se prompt banao
    "Tell me about {topic}"              # Template string
)
print(f"Template: {cp2}")               # Template object print karo
print(f"Input variables: {cp2.input_variables}")  # Variables print karo
print()                                 # Empty line

print("ChatPromptTemplate 2 tarike se bana sakte hain:")  # Summary
print("1. from_messages - multiple roles ke liye")        # Method 1 use case
print("2. from_template - simple single message ke liye") # Method 2 use case

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/02_chat_prompt_template.py
# =============================================================
