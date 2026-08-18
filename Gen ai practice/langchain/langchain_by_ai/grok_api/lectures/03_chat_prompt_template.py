# ================================
# TOPIC: ChatPromptTemplate
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

# ChatPromptTemplate kya hai?
# PromptTemplate sirf text tha, yeh chat messages ke liye hai
# Ismein do roles hote hain: system (AI ko batao kya karna hai) aur human (user ka question)

import os                              # OS module — environment variables ke liye
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain.prompts import ChatPromptTemplate  # Chat template import karo

# Step 1: Chat prompt banao
chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a Python tutor."),  # System message — AI ka role batao
    ("human", "{question}")                 # Human message — user ka question yahan aayega
])

# Step 2: Question fill karo
messages = chat_prompt.format_messages(
    question="What is a decorator?"     # {question} ki jagah yeh value aayegi
)

# Step 3: Result dekho
print("Generated Messages:")
for msg in messages:                    # Har message loop karo
    print(f"Role: {msg.type}")          # Role: system ya human
    print(f"Content: {msg.content}")    # Content: actual text
    print("-" * 30)

# Simple tarika — from_template shortcut
simple_prompt = ChatPromptTemplate.from_template(
    "Tell me about {topic}"             # Sirf human message chahiye to yeh use karo
)
print(f"Simple prompt ready: {simple_prompt}")

# =============================================================
# HOW TO RUN
# =============================================================
# Step 1: cd langchain_by_ai
# Step 2: uv pip install -r requirements.txt
# Step 3: GROQ_API_KEY apni .env file mein daalo
# Step 4: uv run grok_api/lectures/03_chat_prompt_template.py
# Expected Output: System aur human messages print honge
# =============================================================
