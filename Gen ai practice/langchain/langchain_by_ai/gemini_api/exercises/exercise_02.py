# ================================
# TOPIC: ChatPromptTemplate with Persona + Placeholder
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain.prompts import ChatPromptTemplate  # ChatPromptTemplate import
from langchain.prompts import MessagesPlaceholder  # Placeholder import

print("=== ChatPromptTemplate with Persona + Placeholder ===")  # Heading
print()                                # Empty line

# --- Basic Prompt with Persona ---
print("--- Basic: Persona Prompt ---")  # Basic section
persona_prompt = ChatPromptTemplate.from_messages([  # Prompt with persona
    ("system", "You are a Python tutor who explains things using simple analogies."),  # Persona
    ("human", "{question}")              # User question
])

msgs = persona_prompt.format_messages(   # Messages generate
    question="What is a decorator?"     # Example question
)

print("Generated Messages:")            # Output heading
for msg in msgs:                        # Har message
    print(f"  [{msg.type}] {msg.content}")  # Print role + content
print()                                # Empty line

# --- Advanced: With MessagesPlaceholder ---
print("--- Advanced: With MessagesPlaceholder ---")  # Advanced section
advanced_prompt = ChatPromptTemplate.from_messages([  # Advanced prompt
    ("system", "You are a Python tutor."),  # System message
    MessagesPlaceholder(variable_name="history"),  # History placeholder
    ("human", "{question}")              # Current question
])

print("Advanced prompt created with:")  # Structure explain
print("  1. System persona (Python tutor)")  # Component 1
print("  2. MessagesPlaceholder for conversation history")  # Component 2
print("  3. Human question placeholder")  # Component 3
print()                                # Empty line

print("MessagesPlaceholder conversation history inject karne ke liye hai")  # Hindi tip
print("Isse chatbots mein past messages easily add ho jate hain")  # Use case

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/exercises/exercise_02.py
# =============================================================
