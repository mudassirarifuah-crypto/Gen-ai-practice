# ================================
# TOPIC: Exercise — ChatPromptTemplate with Persona + Placeholder
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_core.prompts import ChatPromptTemplate  # ChatPromptTemplate import
from langchain_core.prompts import MessagesPlaceholder  # Placeholder import

# Python tutor persona ke saath chat prompt
chat = ChatPromptTemplate.from_messages([          # Chat prompt banao
    ("system", "You are a Python tutor who explains things using simple analogies."),  # Persona
    ("human", "{question}")                        # User question
])

print("=== ChatPromptTemplate with Persona ===")   # Heading
msgs = chat.format_messages(                       # Messages generate karo
    question="What is a decorator?"                # Question set karo
)
for m in msgs:                                     # Har message print karo
    print(f"  Role: {m.type}")                     # Role
    print(f"  Content: {m.content}")               # Content
    print("-" * 30)                                # Separator

# MessagesPlaceholder ke saath advanced prompt
print("\n--- With MessagesPlaceholder (for memory) ---")  # Advanced section
advanced = ChatPromptTemplate.from_messages([       # Advanced prompt banao
    ("system", "You are a Python tutor."),          # System message
    MessagesPlaceholder(variable_name="history"),   # History placeholder
    ("human", "{question}")                         # Current question
])
print("Advanced prompt with MessagesPlaceholder ready!")  # Confirmation
print("Yeh conversation history inject karne ke liye use hota hai")  # Hindi explain

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/exercises/exercise_02.py
# =============================================================
