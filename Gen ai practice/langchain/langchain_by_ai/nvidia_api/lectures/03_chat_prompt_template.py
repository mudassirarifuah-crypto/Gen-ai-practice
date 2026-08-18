# ================================
# TOPIC: ChatPromptTemplate
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_core.prompts import ChatPromptTemplate  # ChatPromptTemplate import karo

# System + Human messages ke saath prompt banao
chat_prompt = ChatPromptTemplate.from_messages([  # ChatPromptTemplate create karo
    ("system", "You are a helpful Python tutor."),  # System role - AI ka behavior define karo
    ("human", "{question}")                         # Human message - user ka question
])

# Messages generate karo
messages = chat_prompt.format_messages(            # Formatted messages banao
    question="What is a decorator?"                # question variable ki value set karo
)
print("=== ChatPromptTemplate ===")                # Heading print karo
for msg in messages:                               # Har message print karo
    print(f"  Role: {msg.type}")                   # Role (system/human) print karo
    print(f"  Content: {msg.content}")             # Content print karo
    print("-" * 30)                                # Separator line

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/lectures/03_chat_prompt_template.py
# =============================================================
