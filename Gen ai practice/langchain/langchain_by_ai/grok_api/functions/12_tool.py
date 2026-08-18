# ================================
# TOPIC: Tool
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.agents import Tool

# Tool function
def word_count(text: str) -> str:
    count = len(text.split())
    return f"The text has {count} words."

def char_count(text: str) -> str:
    return f"The text has {len(text)} characters."

# Tool objects
tools = [
    Tool(name="WordCounter", func=word_count, description="Counts words in text."),
    Tool(name="CharCounter", func=char_count, description="Counts characters in text."),
]

print("=== LangChain Tool ===")
for t in tools:
    print(f"Tool: {t.name} — {t.description}")

test = "Hello world"
print(f"\nTest with: '{test}'")
print(f"  {word_count(test)}")
print(f"  {char_count(test)}")
print("\ndescription field important hai — LLM ise padhkar tool select karta hai")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/12_tool.py
# =============================================================
