# ================================
# TOPIC: ChatPromptTemplate
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain.prompts import ChatPromptTemplate

# Chat prompt with system + human
chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{question}")
])
print("=== ChatPromptTemplate ===")
messages = chat_prompt.format_messages(question="What is LangChain?")
for msg in messages:
    print(f"  [{msg.type}] {msg.content}")

# Shortcut: from_template
simple = ChatPromptTemplate.from_template("Tell me about {topic}")
print(f"From template: {simple}")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/02_chat_prompt_template.py
# =============================================================
