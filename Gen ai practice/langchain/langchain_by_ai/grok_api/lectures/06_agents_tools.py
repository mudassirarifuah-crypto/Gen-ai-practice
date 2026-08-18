# ================================
# TOPIC: Agents & Tools
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

# Agent kya hai?
# Agent ek smart program hai jo khud decide karta hai ki kaunsa tool use karna hai
# Jaise ek assistant jiske paas different tools hain

import os                              # OS module — environment variables ke liye
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_groq import ChatGroq    # Groq API ka client
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.agents import Tool      # Tool class — agent ko kaam sikhane ke liye

# Tool 1: Word Counter
def word_count(text: str) -> str:
    count = len(text.split())          # Words count karo
    return f"The text has {count} words."

# Tool 2: Character Counter
def char_count(text: str) -> str:
    return f"The text has {len(text)} characters."

# Tools ki list banao
tools = [
    Tool(
        name="WordCounter",            # Tool ka naam
        func=word_count,               # Tool ka function
        description="Counts words in text. Input: a string."
    ),
    Tool(
        name="CharCounter",
        func=char_count,
        description="Counts characters in text. Input: a string."
    )
]

print("=== Tools Created ===")
for t in tools:
    print(f"Tool: {t.name} — {t.description}")

# Tools ko manually test karo
print("\n=== Manual Test ===")
test_text = "The quick brown fox"
print(f"Input: '{test_text}'")
print(f"  {word_count(test_text)}")
print(f"  {char_count(test_text)}")

print("\nAgent initialize karne ka tarika:")
print("  agent = initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION)")
print("  agent.run('Count words in Hello World')")

# =============================================================
# HOW TO RUN
# =============================================================
# Step 1: cd langchain_by_ai
# Step 2: uv pip install -r requirements.txt
# Step 3: GROQ_API_KEY apni .env file mein daalo
# Step 4: uv run grok_api/lectures/06_agents_tools.py
# Expected Output: Tools create hue aur test hua
# =============================================================
