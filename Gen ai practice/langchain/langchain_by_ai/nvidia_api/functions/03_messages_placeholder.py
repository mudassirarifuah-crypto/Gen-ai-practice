# ================================
# TOPIC: MessagesPlaceholder
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder  # Import classes
from langchain_core.messages import HumanMessage, AIMessage  # Message types import

# MessagesPlaceholder ke saath prompt banao
prompt = ChatPromptTemplate.from_messages([          # Prompt create karo
    ("system", "You are a helpful assistant."),      # System message
    MessagesPlaceholder(variable_name="history"),    # Placeholder — history inject karega
    ("human", "{input}")                              # Current user input
])

print("=== MessagesPlaceholder ===")                 # Heading
print(f"Input variables: {prompt.input_variables}")  # Variables dikhao
print("Placeholder 'history' messages ki list inject karega")  # Explain

# Sample history messages banao
history = [                                          # Sample conversation history
    HumanMessage(content="Hi, I'm Alice"),            # User message
    AIMessage(content="Hello Alice! How can I help?"),  # AI message
]
print(f"\nSample history: {len(history)} messages")  # History count
for m in history:                                    # Har message print karo
    print(f"  {m.type}: {m.content}")                # Type + content

print("\nYeh conversation memory ke saath use hota hai — chat history inject karne ke liye")  # Use case

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/03_messages_placeholder.py
# =============================================================
