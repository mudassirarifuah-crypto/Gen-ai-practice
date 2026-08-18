# ================================
# TOPIC: Exercise — ChatPromptTemplate with Persona
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder

# Python tutor persona ke saath chat prompt
chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a Python tutor who explains things using simple analogies."),
    ("human", "{question}")
])

messages = chat_prompt.format_messages(question="What is a decorator?")
print("Generated Chat Messages:")
for msg in messages:
    print(f"  Role: {msg.type}")
    print(f"  Content: {msg.content}")
    print("-" * 30)

# Advanced: MessagesPlaceholder ke saath
print("--- With MessagesPlaceholder (for memory) ---")
advanced = ChatPromptTemplate.from_messages([
    ("system", "You are a Python tutor."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}")
])
print("Advanced prompt with MessagesPlaceholder created!")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/exercises/exercise_02.py
# =============================================================
