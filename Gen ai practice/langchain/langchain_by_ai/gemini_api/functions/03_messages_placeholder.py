# ================================
# TOPIC: MessagesPlaceholder with History
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder  # Import classes
from langchain_core.messages import HumanMessage, AIMessage  # Message types import

print("=== MessagesPlaceholder ===")   # Heading print karo
print("MessagesPlaceholder conversation history inject karne ke liye hai")  # Explain
print()                                # Empty line

# Prompt with MessagesPlaceholder
prompt = ChatPromptTemplate.from_messages([  # Prompt banao
    ("system", "You are a helpful assistant."),  # System message
    MessagesPlaceholder(variable_name="history"),  # Yahan history inject hogi
    ("human", "{input}")                  # Current user input
])

print("Prompt Structure:")              # Structure heading
print(f"  Input variables: {prompt.input_variables}")  # Variables print
print("  Placeholder 'history' messages ki list inject karega")  # Explain
print()                                # Empty line

# Sample history banate hain
history = [                             # Past conversation history
    HumanMessage(content="Hi, I'm Alice"),  # User message
    AIMessage(content="Hello Alice! How can I help?"),  # AI response
    HumanMessage(content="What is Python?"),  # User message
    AIMessage(content="Python is a programming language."),  # AI response
]

print("Sample History:")                # History output
for i, msg in enumerate(history):       # Har message loop karo
    print(f"  [{i}] {msg.type}: {msg.content}")  # Message print karo
print(f"Total history messages: {len(history)}")  # Count print karo
print()                                # Empty line

print("MessagesPlaceholder memory ke saath chatbots mein use hota hai")  # Use case

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/03_messages_placeholder.py
# =============================================================
